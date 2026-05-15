
from fastapi import APIRouter, HTTPException, Query

from src.core.logger import get_logger
from src.monitoring.metrics import metrics_collector
from src.schemas.module import (
    LogModule,
    ModuleBatchGenerateRequest,
    ModuleGenerateRequest,
    ModuleTemplateMapping,
)
from src.services.module_service import module_service
from src.storage.db_storage import storage
from src.utils.log_generator import LogGenerator
from src.utils.transport import LogTransport

router = APIRouter(prefix="/api/modules", tags=["模块管理"])
logger = get_logger(__name__)

@router.get("/tree")
def get_module_tree():
    tree = module_service.get_module_tree()
    return {"modules": tree}

@router.get("/stats")
def get_module_stats():
    return module_service.get_module_stats()

@router.post("/initialize")
def initialize_modules():
    result = module_service.initialize_modules()
    return result

@router.get("")
def get_all_modules():
    modules = module_service.get_all_modules()
    return {"modules": modules, "count": len(modules)}

@router.get("/codes")
def get_module_codes():
    modules = module_service.get_all_modules()
    codes = [{"code": m["code"], "name": m["name"], "level": m["level"]} for m in modules]
    return {"modules": codes}

@router.get("/{module_code}")
def get_module(module_code: str):
    module = module_service.get_module_by_code(module_code)
    if not module:
        raise HTTPException(status_code=404, detail="模块不存在")
    return module

@router.post("")
def create_module(module: LogModule):
    try:
        result = module_service.create_module(module)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{module_id}")
def update_module(module_id: str, module: LogModule):
    result = module_service.update_module(module_id, module)
    if not result:
        raise HTTPException(status_code=404, detail="模块不存在")
    return result

@router.delete("/{module_id}")
def delete_module(module_id: str):
    success = module_service.delete_module(module_id)
    if not success:
        raise HTTPException(status_code=404, detail="模块不存在")
    return {"status": "deleted"}

@router.get("/{module_code}/templates")
def get_module_templates(
    module_code: str,
    category: str | None = Query(None, description="日志类别过滤")
):
    templates = module_service.get_module_templates(module_code, category)
    return {"templates": templates, "count": len(templates)}

@router.get("/{module_code}/categories")
def get_module_categories(module_code: str):
    categories = module_service.get_templates_by_category(module_code)
    return {"categories": list(categories.keys())}

@router.get("/{module_code}/detail")
def get_module_detail(module_code: str):
    module = module_service.get_module_by_code(module_code)
    if not module:
        raise HTTPException(status_code=404, detail="模块不存在")

    templates_by_category = module_service.get_templates_by_category(module_code)
    total_templates = sum(len(templates) for templates in templates_by_category.values())

    return {
        "module": module,
        "templates_by_category": templates_by_category,
        "total_templates": total_templates
    }

@router.post("/template/mapping")
def add_template_to_module(mapping: ModuleTemplateMapping):
    result = module_service.add_template_to_module(
        module_id=mapping.module_id,
        template_id=mapping.template_id,
        log_category=mapping.log_category,
        weight=mapping.weight
    )
    if not result:
        raise HTTPException(status_code=404, detail="模块或模板不存在")
    return result

@router.delete("/template/mapping")
def remove_template_from_module(
    module_id: str = Query(...),
    template_id: str = Query(...)
):
    success = module_service.remove_template_from_module(module_id, template_id)
    if not success:
        raise HTTPException(status_code=404, detail="映射不存在")
    return {"status": "removed"}

def _resolve_counts(total_count: int, template_count: int) -> list[int]:
    base = max(1, total_count // template_count)
    remainder = total_count - base * template_count
    counts = [base + 1] * remainder + [base] * (template_count - remainder)
    return counts[:template_count]


def _resolve_random_count(request: ModuleGenerateRequest, template_count: int) -> int:
    if request.count is not None:
        return min(request.count, template_count)
    return request.random_count


@router.post("/{module_code}/generate")
def generate_by_module(module_code: str, request: ModuleGenerateRequest):
    module = module_service.get_module_by_code(module_code)
    if not module:
        raise HTTPException(status_code=404, detail="模块不存在")

    generator = LogGenerator()
    all_logs = []

    templates_data = module_service.get_module_templates(module_code, request.category)

    if not templates_data:
        return {"module_code": module_code, "total_generated": 0, "logs": []}

    if request.random:
        n = _resolve_random_count(request, len(templates_data))
        if n > 0:
            import random
            selected = random.sample(templates_data, min(n, len(templates_data)))
            for template_info in selected:
                template = storage.get_template(template_info["template_id"])
                if template:
                    logs = generator.generate_batch_logs(template, 1)
                    for log in logs:
                        log["log_category"] = template_info["log_category"]
                        log["template_name"] = template_info["template_name"]
                    all_logs.extend(logs)
    else:
        if request.count is not None:
            counts = _resolve_counts(request.count, len(templates_data))
        else:
            counts = [request.count_per_template] * len(templates_data)
        for template_info, cpt in zip(templates_data, counts):
            template = storage.get_template(template_info["template_id"])
            if template:
                logs = generator.generate_batch_logs(template, cpt)
                for log in logs:
                    log["log_category"] = template_info["log_category"]
                    log["template_name"] = template_info["template_name"]
                all_logs.extend(logs)

    metrics_collector.record_log_generated(len(all_logs))
    return {
        "module_code": module_code,
        "category": request.category,
        "total_generated": len(all_logs),
        "logs": all_logs
    }

@router.post("/{module_code}/generate-and-send")
async def generate_and_send_by_module(module_code: str, request: ModuleGenerateRequest):
    transport_config = storage.get_transport(request.transport_id)
    if not transport_config:
        raise HTTPException(status_code=404, detail="输出配置不存在")

    module = module_service.get_module_by_code(module_code)
    if not module:
        raise HTTPException(status_code=404, detail="模块不存在")

    generator = LogGenerator()
    transport = LogTransport(transport_config)
    all_logs = []

    templates_data = module_service.get_module_templates(module_code, request.category)

    if not templates_data:
        return {"module_code": module_code, "total_generated": 0, "total_sent": 0, "failed": 0}

    if request.random:
        n = _resolve_random_count(request, len(templates_data))
        if n > 0:
            import random
            selected = random.sample(templates_data, min(n, len(templates_data)))
            for template_info in selected:
                template = storage.get_template(template_info["template_id"])
                if template:
                    logs = generator.generate_batch_logs(template, 1)
                    for log in logs:
                        log["log_category"] = template_info["log_category"]
                        log["template_name"] = template_info["template_name"]
                    all_logs.extend(logs)
    else:
        if request.count is not None:
            counts = _resolve_counts(request.count, len(templates_data))
        else:
            counts = [request.count_per_template] * len(templates_data)
        for template_info, cpt in zip(templates_data, counts):
            template = storage.get_template(template_info["template_id"])
            if template:
                logs = generator.generate_batch_logs(template, cpt)
                for log in logs:
                    log["log_category"] = template_info["log_category"]
                    log["template_name"] = template_info["template_name"]
                all_logs.extend(logs)

    log_contents = [log["content"] for log in all_logs]
    results = await transport.send_concurrent(log_contents, request.concurrent or 10)

    metrics_collector.record_log_generated(len(all_logs))
    metrics_collector.record_log_sent(results["success"])

    for log in all_logs:
        storage.save_sent_log(
            template_id=log.get("template_id", ""),
            transport_id=request.transport_id,
            content=log["content"],
            level=log.get("level", "INFO"),
            device_type=log.get("device_type", ""),
            status="success"
        )

    return {
        "module_code": module_code,
        "category": request.category,
        "total_generated": len(all_logs),
        "total_sent": results["success"],
        "failed": results["failed"],
        "transport": transport_config.name
    }

@router.post("/generate/batch")
def generate_by_multiple_modules(request: ModuleBatchGenerateRequest):
    all_results = []

    for module_code in request.module_codes:
        module = module_service.get_module_by_code(module_code)
        if not module:
            continue

        generator = LogGenerator()
        templates_data = module_service.get_module_templates(module_code)

        if request.categories:
            templates_data = [t for t in templates_data if t["log_category"] in request.categories]

        if not templates_data:
            continue

        if request.random:
            rc = request.random_count
            if request.count is not None:
                rc = min(request.count, len(templates_data))
            if rc > 0:
                import random
                selected = random.sample(templates_data, min(rc, len(templates_data)))
            else:
                selected = []
        else:
            selected = templates_data

        if request.count is not None and len(selected) > 0:
            counts = _resolve_counts(request.count, len(selected))
        else:
            counts = [request.count_per_template] * len(selected)

        module_logs = []
        for template_info, cpt in zip(selected, counts):
            template = storage.get_template(template_info["template_id"])
            if template:
                logs = generator.generate_batch_logs(template, cpt)
                for log in logs:
                    log["log_category"] = template_info["log_category"]
                    log["template_name"] = template_info["template_name"]
                module_logs.extend(logs)

        all_results.append({
            "module_code": module_code,
            "module_name": module["name"],
            "total_generated": len(module_logs),
            "logs": module_logs
        })

    return {
        "total_modules": len(all_results),
        "total_logs": sum(r["total_generated"] for r in all_results),
        "results": all_results
    }
