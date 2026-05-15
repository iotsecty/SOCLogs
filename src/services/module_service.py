import uuid

from sqlalchemy.orm import Session

from src.models.log_models import LogModuleDB, LogTemplateDB, ModuleTemplateMappingDB
from src.schemas.module import LogModule
from src.storage.database import get_db


class ModuleService:
    DEFAULT_MODULES = [
        {"name": "Linux系统", "code": "linux", "level": 1, "icon": "🐧", "sort_order": 1},
        {"name": "Windows系统", "code": "windows", "level": 1, "icon": "🪟", "sort_order": 2},
        {"name": "网络安全设备", "code": "network_security", "level": 1, "icon": "🔥", "sort_order": 3},
        {"name": "数据库", "code": "database", "level": 1, "icon": "🗄️", "sort_order": 4},
        {"name": "云服务平台", "code": "cloud", "level": 1, "icon": "☁️", "sort_order": 5},
        {"name": "Web中间件", "code": "middleware", "level": 1, "icon": "🌐", "sort_order": 6},

        {"name": "CentOS/RHEL", "code": "linux_centos", "parent_code": "linux", "level": 2, "sort_order": 11},
        {"name": "Ubuntu/Debian", "code": "linux_ubuntu", "parent_code": "linux", "level": 2, "sort_order": 12},
        {"name": "Kylin麒麟", "code": "linux_kylin", "parent_code": "linux", "level": 2, "sort_order": 13},
        {"name": "UOS统信", "code": "linux_uos", "parent_code": "linux", "level": 2, "sort_order": 14},

        {"name": "Windows Server", "code": "windows_server", "parent_code": "windows", "level": 2, "sort_order": 21},
        {"name": "Windows Desktop", "code": "windows_desktop", "parent_code": "windows", "level": 2, "sort_order": 22},

        {"name": "Cisco防火墙", "code": "fw_cisco", "parent_code": "network_security", "level": 2, "sort_order": 31},
        {"name": "Fortinet FortiGate", "code": "fw_fortinet", "parent_code": "network_security", "level": 2, "sort_order": 32},
        {"name": "华为防火墙", "code": "fw_huawei", "parent_code": "network_security", "level": 2, "sort_order": 33},
        {"name": "深信服", "code": "fw_sangfor", "parent_code": "network_security", "level": 2, "sort_order": 34},
        {"name": "绿盟", "code": "fw_nsfocus", "parent_code": "network_security", "level": 2, "sort_order": 35},
        {"name": "奇安信", "code": "fw_qianxin", "parent_code": "network_security", "level": 2, "sort_order": 36},
        {"name": "Palo Alto", "code": "fw_paloalto", "parent_code": "network_security", "level": 2, "sort_order": 37},
        {"name": "Juniper", "code": "fw_juniper", "parent_code": "network_security", "level": 2, "sort_order": 38},

        {"name": "Snort IDS", "code": "ids_snort", "parent_code": "network_security", "level": 2, "sort_order": 41},
        {"name": "Suricata", "code": "ids_suricata", "parent_code": "network_security", "level": 2, "sort_order": 42},

        {"name": "F5 BigIP", "code": "lb_f5", "parent_code": "network_security", "level": 2, "sort_order": 51},
        {"name": "HAProxy", "code": "lb_haproxy", "parent_code": "network_security", "level": 2, "sort_order": 52},

        {"name": "Cisco交换机", "code": "switch_cisco", "parent_code": "network_security", "level": 2, "sort_order": 61},
        {"name": "华为交换机", "code": "switch_huawei", "parent_code": "network_security", "level": 2, "sort_order": 62},

        {"name": "MySQL", "code": "db_mysql", "parent_code": "database", "level": 2, "sort_order": 71},
        {"name": "PostgreSQL", "code": "db_postgresql", "parent_code": "database", "level": 2, "sort_order": 72},
        {"name": "Oracle", "code": "db_oracle", "parent_code": "database", "level": 2, "sort_order": 73},
        {"name": "SQL Server", "code": "db_sqlserver", "parent_code": "database", "level": 2, "sort_order": 74},
        {"name": "达梦DM", "code": "db_dameng", "parent_code": "database", "level": 2, "sort_order": 75},
        {"name": "人大金仓", "code": "db_kingbase", "parent_code": "database", "level": 2, "sort_order": 76},
        {"name": "华为GaussDB", "code": "db_gaussdb", "parent_code": "database", "level": 2, "sort_order": 77},
        {"name": "Redis", "code": "db_redis", "parent_code": "database", "level": 2, "sort_order": 78},
        {"name": "MongoDB", "code": "db_mongodb", "parent_code": "database", "level": 2, "sort_order": 79},

        {"name": "阿里云", "code": "cloud_aliyun", "parent_code": "cloud", "level": 2, "sort_order": 81},
        {"name": "腾讯云", "code": "cloud_tencent", "parent_code": "cloud", "level": 2, "sort_order": 82},
        {"name": "华为云", "code": "cloud_huawei", "parent_code": "cloud", "level": 2, "sort_order": 83},
        {"name": "AWS", "code": "cloud_aws", "parent_code": "cloud", "level": 2, "sort_order": 84},
        {"name": "Azure", "code": "cloud_azure", "parent_code": "cloud", "level": 2, "sort_order": 85},
        {"name": "GCP", "code": "cloud_gcp", "parent_code": "cloud", "level": 2, "sort_order": 86},

        {"name": "Nginx", "code": "mw_nginx", "parent_code": "middleware", "level": 2, "sort_order": 91},
        {"name": "Apache", "code": "mw_apache", "parent_code": "middleware", "level": 2, "sort_order": 92},
        {"name": "东方通TongWeb", "code": "mw_tongweb", "parent_code": "middleware", "level": 2, "sort_order": 93},
        {"name": "宝兰德BES", "code": "mw_bes", "parent_code": "middleware", "level": 2, "sort_order": 94},
        {"name": "Tomcat", "code": "mw_tomcat", "parent_code": "middleware", "level": 2, "sort_order": 95},
        {"name": "Jetty", "code": "mw_jetty", "parent_code": "middleware", "level": 2, "sort_order": 96},
        {"name": "WebLogic", "code": "mw_weblogic", "parent_code": "middleware", "level": 2, "sort_order": 97},
        {"name": "WebSphere", "code": "mw_websphere", "parent_code": "middleware", "level": 2, "sort_order": 98},

        {"name": "Kubernetes", "code": "cloud_k8s", "parent_code": "cloud", "level": 2, "sort_order": 101},
        {"name": "Docker", "code": "cloud_docker", "parent_code": "cloud", "level": 2, "sort_order": 102},
        {"name": "Istio", "code": "cloud_istio", "parent_code": "cloud", "level": 2, "sort_order": 103},
    ]

    def __init__(self):
        pass

    def _get_db(self, db: Session = None):
        return db if db is not None else next(get_db())

    def _close_db(self, db: Session, owned: bool):
        if owned:
            db.close()

    def initialize_modules(self, db: Session = None):
        owned = db is None
        db = self._get_db(db)
        try:
            existing_count = db.query(LogModuleDB).count()
            if existing_count > 0:
                return {"status": "already_initialized", "count": existing_count}

            code_to_id = {}
            for module_data in self.DEFAULT_MODULES:
                parent_id = None
                if "parent_code" in module_data and module_data["parent_code"] in code_to_id:
                    parent_id = code_to_id[module_data["parent_code"]]

                db_module = LogModuleDB(
                    id=str(uuid.uuid4()),
                    name=module_data["name"],
                    code=module_data["code"],
                    parent_id=parent_id,
                    level=module_data["level"],
                    description=module_data.get("description"),
                    icon=module_data.get("icon"),
                    sort_order=module_data.get("sort_order", 0),
                    enabled=True
                )
                db.add(db_module)
                db.commit()
                db.refresh(db_module)
                code_to_id[module_data["code"]] = db_module.id

            return {"status": "initialized", "count": len(self.DEFAULT_MODULES)}
        finally:
            self._close_db(db, owned)

    def get_all_modules(self, db: Session = None) -> list[dict]:
        owned = db is None
        db = self._get_db(db)
        try:
            modules = db.query(LogModuleDB).filter(LogModuleDB.enabled == True).order_by(LogModuleDB.sort_order).all()
            return [self._module_to_dict(m) for m in modules]
        finally:
            self._close_db(db, owned)

    def get_module_tree(self, db: Session = None) -> list[dict]:
        modules = self.get_all_modules(db)
        return self._build_tree(modules)

    def _build_tree(self, modules: list[dict]) -> list[dict]:
        module_map = {m["id"]: {**m, "children": []} for m in modules}
        roots = []

        for m in modules:
            if m["parent_id"] and m["parent_id"] in module_map:
                module_map[m["parent_id"]]["children"].append(module_map[m["id"]])
            else:
                roots.append(module_map[m["id"]])

        return roots

    def get_module_by_code(self, code: str, db: Session = None) -> dict | None:
        owned = db is None
        db = self._get_db(db)
        try:
            module = db.query(LogModuleDB).filter(
                LogModuleDB.code == code,
                LogModuleDB.enabled == True
            ).first()
            return self._module_to_dict(module) if module else None
        finally:
            self._close_db(db, owned)

    def get_module_by_id(self, module_id: str, db: Session = None) -> dict | None:
        owned = db is None
        db = self._get_db(db)
        try:
            module = db.query(LogModuleDB).filter(
                LogModuleDB.id == module_id,
                LogModuleDB.enabled == True
            ).first()
            return self._module_to_dict(module) if module else None
        finally:
            self._close_db(db, owned)

    def _module_to_dict(self, module: LogModuleDB) -> dict:
        return {
            "id": module.id,
            "name": module.name,
            "code": module.code,
            "parent_id": module.parent_id,
            "level": module.level,
            "description": module.description,
            "icon": module.icon,
            "sort_order": module.sort_order,
            "enabled": module.enabled
        }

    def create_module(self, module: LogModule, db: Session = None) -> dict:
        owned = db is None
        db = self._get_db(db)
        try:
            db_module = LogModuleDB(
                id=str(uuid.uuid4()),
                name=module.name,
                code=module.code,
                parent_id=module.parent_id,
                level=module.level,
                description=module.description,
                icon=module.icon,
                sort_order=module.sort_order,
                enabled=module.enabled
            )
            db.add(db_module)
            db.commit()
            db.refresh(db_module)
            return self._module_to_dict(db_module)
        finally:
            self._close_db(db, owned)

    def update_module(self, module_id: str, module: LogModule, db: Session = None) -> dict | None:
        owned = db is None
        db = self._get_db(db)
        try:
            db_module = db.query(LogModuleDB).filter(LogModuleDB.id == module_id).first()
            if not db_module:
                return None

            db_module.name = module.name
            db_module.code = module.code
            db_module.parent_id = module.parent_id
            db_module.level = module.level
            db_module.description = module.description
            db_module.icon = module.icon
            db_module.sort_order = module.sort_order
            db_module.enabled = module.enabled

            db.commit()
            db.refresh(db_module)
            return self._module_to_dict(db_module)
        finally:
            self._close_db(db, owned)

    def delete_module(self, module_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_db(db)
        try:
            db_module = db.query(LogModuleDB).filter(LogModuleDB.id == module_id).first()
            if not db_module:
                return False

            db.query(ModuleTemplateMappingDB).filter(ModuleTemplateMappingDB.module_id == module_id).delete()

            children = db.query(LogModuleDB).filter(LogModuleDB.parent_id == module_id).all()
            for child in children:
                child.parent_id = None

            db.delete(db_module)
            db.commit()
            return True
        finally:
            self._close_db(db, owned)

    def get_module_templates(self, module_code: str, category: str = None, db: Session = None) -> list[dict]:
        owned = db is None
        db = self._get_db(db)
        try:
            module = self.get_module_by_code(module_code, db)
            if not module:
                return []

            query = db.query(ModuleTemplateMappingDB).filter(
                ModuleTemplateMappingDB.module_id == module["id"],
                ModuleTemplateMappingDB.enabled == True
            )

            if category:
                query = query.filter(ModuleTemplateMappingDB.log_category == category)

            mappings = query.all()
            result = []

            for mapping in mappings:
                template = db.query(LogTemplateDB).filter(
                    LogTemplateDB.id == mapping.template_id,
                    LogTemplateDB.enabled == True
                ).first()

                if template:
                    result.append({
                        "mapping_id": mapping.id,
                        "template_id": template.id,
                        "template_name": template.name,
                        "log_category": mapping.log_category,
                        "weight": mapping.weight,
                        "log_type": template.log_type.value,
                        "device_type": template.device_type.value,
                        "level": template.level.value,
                        "description": template.description
                    })

            return result
        finally:
            self._close_db(db, owned)

    def get_templates_by_category(self, module_code: str, db: Session = None) -> dict[str, list[dict]]:
        templates = self.get_module_templates(module_code, db=db)
        categories = {}

        for t in templates:
            cat = t["log_category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(t)

        return categories

    def add_template_to_module(self, module_id: str, template_id: str, log_category: str, weight: int = 1, db: Session = None) -> dict | None:
        owned = db is None
        db = self._get_db(db)
        try:
            existing = db.query(ModuleTemplateMappingDB).filter(
                ModuleTemplateMappingDB.module_id == module_id,
                ModuleTemplateMappingDB.template_id == template_id
            ).first()

            if existing:
                existing.log_category = log_category
                existing.weight = weight
                db.commit()
                db.refresh(existing)
                return {"id": existing.id, "module_id": existing.module_id, "template_id": existing.template_id}

            mapping = ModuleTemplateMappingDB(
                id=str(uuid.uuid4()),
                module_id=module_id,
                template_id=template_id,
                log_category=log_category,
                weight=weight,
                enabled=True
            )
            db.add(mapping)
            db.commit()
            db.refresh(mapping)

            return {"id": mapping.id, "module_id": mapping.module_id, "template_id": mapping.template_id, "log_category": mapping.log_category, "weight": mapping.weight}
        finally:
            self._close_db(db, owned)

    def remove_template_from_module(self, module_id: str, template_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_db(db)
        try:
            result = db.query(ModuleTemplateMappingDB).filter(
                ModuleTemplateMappingDB.module_id == module_id,
                ModuleTemplateMappingDB.template_id == template_id
            ).delete()
            db.commit()
            return result > 0
        finally:
            self._close_db(db, owned)

    def auto_map_templates(self, module_id: str, db: Session = None) -> dict:
        owned = db is None
        db = self._get_db(db)
        try:
            module = db.query(LogModuleDB).filter(LogModuleDB.id == module_id).first()
            if not module:
                return {"error": "Module not found"}

            templates = db.query(LogTemplateDB).filter(LogTemplateDB.enabled == True).all()
            count = 0
            for template in templates:
                existing = db.query(ModuleTemplateMappingDB).filter(
                    ModuleTemplateMappingDB.module_id == module_id,
                    ModuleTemplateMappingDB.template_id == template.id
                ).first()
                if existing:
                    continue
                mapping = ModuleTemplateMappingDB(
                    id=str(uuid.uuid4()),
                    module_id=module_id,
                    template_id=template.id,
                    log_category="auto",
                    weight=1,
                    enabled=True
                )
                db.add(mapping)
                count += 1
            db.commit()
            return {"status": "completed", "mappings_created": count}
        finally:
            self._close_db(db, owned)

    def auto_map_all_modules(self, db: Session = None) -> dict:
        owned = db is None
        db = self._get_db(db)
        try:
            existing_mappings = db.query(ModuleTemplateMappingDB).count()
            if existing_mappings > 0:
                return {"status": "already_mapped", "existing_count": existing_mappings}

            device_type_to_module_codes = {
                "server": ["linux_centos", "linux_ubuntu", "linux_kylin", "linux_uos", "windows_server", "windows_desktop"],
                "firewall": ["fw_cisco", "fw_fortinet", "fw_huawei", "fw_sangfor", "fw_nsfocus", "fw_qianxin", "fw_paloalto", "fw_juniper"],
                "ids": ["ids_snort", "ids_suricata"],
                "switch": ["switch_cisco", "switch_huawei"],
                "database": ["db_mysql", "db_postgresql", "db_oracle", "db_sqlserver", "db_dameng", "db_kingbase", "db_gaussdb", "db_redis", "db_mongodb"],
                "application": ["mw_nginx", "mw_apache", "mw_tongweb", "mw_bes", "mw_tomcat", "mw_jetty", "mw_weblogic", "mw_websphere",
                                "cloud_aliyun", "cloud_tencent", "cloud_huawei", "cloud_aws", "cloud_azure", "cloud_gcp",
                                "cloud_k8s", "cloud_docker", "cloud_istio"],
            }

            module_code_to_id = {}
            for m in db.query(LogModuleDB).filter(LogModuleDB.enabled == True).all():
                module_code_to_id[m.code] = m.id

            templates = db.query(LogTemplateDB).filter(LogTemplateDB.enabled == True).all()
            total_mapped = 0
            skipped = 0

            name_to_specific_module = {
                "ssh": ["linux_centos", "linux_ubuntu"],
                "nginx": ["mw_nginx"],
                "apache": ["mw_apache"],
                "tomcat": ["mw_tomcat"],
                "mysql": ["db_mysql"],
                "postgresql": ["db_postgresql"],
                "oracle": ["db_oracle"],
                "sql server": ["db_sqlserver"],
                "redis": ["db_redis"],
                "mongodb": ["db_mongodb"],
                "cisco": ["fw_cisco", "switch_cisco"],
                "fortinet": ["fw_fortinet"],
                "huawei": ["fw_huawei", "switch_huawei"],
                "palo alto": ["fw_paloalto"],
                "juniper": ["fw_juniper"],
                "snort": ["ids_snort"],
                "suricata": ["ids_suricata"],
                "kylin": ["linux_kylin"],
                "uos": ["linux_uos"],
                "windows": ["windows_server", "windows_desktop"],
                "centos": ["linux_centos"],
                "ubuntu": ["linux_ubuntu"],
                "rhel": ["linux_centos"],
                "debian": ["linux_ubuntu"],
                "kubernetes": ["cloud_k8s"],
                "k8s": ["cloud_k8s"],
                "docker": ["cloud_docker"],
                "aliyun": ["cloud_aliyun"],
                "tencent": ["cloud_tencent"],
                "aws": ["cloud_aws"],
                "azure": ["cloud_azure"],
                "gcp": ["cloud_gcp"],
                "tongweb": ["mw_tongweb"],
                "bes": ["mw_bes"],
                "weblogic": ["mw_weblogic"],
                "websphere": ["mw_websphere"],
                "jetty": ["mw_jetty"],
                "dameng": ["db_dameng"],
                "kingbase": ["db_kingbase"],
                "gaussdb": ["db_gaussdb"],
            }

            for template in templates:
                device_type = template.device_type.value if hasattr(template.device_type, 'value') else template.device_type
                template_name = template.name.lower()
                template_name_cn = template.name.lower()

                specific_modules = set()
                for keyword, module_codes in name_to_specific_module.items():
                    if keyword in template_name or keyword in template_name_cn:
                        for mc in module_codes:
                            if mc in module_code_to_id:
                                specific_modules.add(mc)

                if specific_modules:
                    target_module_codes = list(specific_modules)
                else:
                    target_module_codes = device_type_to_module_codes.get(device_type, [])

                for module_code in target_module_codes:
                    module_id = module_code_to_id.get(module_code)
                    if not module_id:
                        continue

                    existing = db.query(ModuleTemplateMappingDB).filter(
                        ModuleTemplateMappingDB.module_id == module_id,
                        ModuleTemplateMappingDB.template_id == template.id
                    ).first()
                    if existing:
                        skipped += 1
                        continue

                    mapping = ModuleTemplateMappingDB(
                        id=str(uuid.uuid4()),
                        module_id=module_id,
                        template_id=template.id,
                        log_category=device_type,
                        weight=1,
                        enabled=True
                    )
                    db.add(mapping)
                    total_mapped += 1

            db.commit()
            return {"status": "completed", "mappings_created": total_mapped, "skipped": skipped, "templates": len(templates)}
        finally:
            self._close_db(db, owned)

    def get_module_stats(self, db: Session = None) -> dict:
        owned = db is None
        db = self._get_db(db)
        try:
            total_modules = db.query(LogModuleDB).filter(LogModuleDB.enabled == True).count()
            total_mappings = db.query(ModuleTemplateMappingDB).filter(ModuleTemplateMappingDB.enabled == True).count()

            level_counts = {}
            for level in [1, 2, 3]:
                count = db.query(LogModuleDB).filter(
                LogModuleDB.enabled == True,
                LogModuleDB.level == level
                ).count()
                level_counts[f"level_{level}"] = count

            return {
                "total_modules": total_modules,
                "total_mappings": total_mappings,
                "by_level": level_counts
            }
        finally:
            self._close_db(db, owned)

module_service = ModuleService()
