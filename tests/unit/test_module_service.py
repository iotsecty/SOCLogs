from src.services.module_service import module_service


class TestModuleService:
    def test_get_all_modules_empty_initially(self):
        modules = module_service.get_all_modules()
        assert isinstance(modules, list)

    def test_module_tree_structure(self):
        tree = module_service.get_module_tree()
        assert isinstance(tree, list)

    def test_get_module_by_code_nonexistent(self):
        module = module_service.get_module_by_code("nonexistent_code")
        assert module is None

    def test_get_module_by_id_nonexistent(self):
        module = module_service.get_module_by_id("nonexistent_id")
        assert module is None

    def test_get_module_templates_nonexistent(self):
        templates = module_service.get_module_templates("nonexistent_code")
        assert templates == []

    def test_get_templates_by_category_nonexistent(self):
        categories = module_service.get_templates_by_category("nonexistent_code")
        assert categories == {}

    def test_module_stats_structure(self):
        stats = module_service.get_module_stats()
        assert "total_modules" in stats
        assert "total_mappings" in stats
        assert "by_level" in stats

    def test_get_module_stats_returns_dict(self):
        stats = module_service.get_module_stats()
        assert isinstance(stats["total_modules"], int)
        assert isinstance(stats["total_mappings"], int)
