import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "static" / "index.html").read_text(encoding="utf-8")
JS = "\n".join(
    path.read_text(encoding="utf-8")
    for path in sorted((ROOT / "static" / "js").glob("*.js"))
)


def test_script_files_exist_and_ordered():
    scripts = re.findall(r'<script src="([^"]+)"></script>', HTML)
    normalized = [script.split("?")[0] for script in scripts]
    assert "/static/js/apiClient.js" in normalized
    assert "/static/js/main.js" in normalized
    assert normalized.index("/static/js/apiClient.js") < normalized.index("/static/js/main.js")
    for script in scripts:
        assert (ROOT / script.split("?")[0].lstrip("/")).exists()


def test_navigation_targets_have_tab_content():
    views = set(re.findall(r'data-view="([^"]+)"', HTML))
    tabs = set(re.findall(r'<div id="([^"]+)" class="tab-content', HTML))
    assert views <= tabs
    assert views == {"dashboard", "templates", "generate", "scheduler", "history", "config"}


def test_get_element_by_id_references_exist():
    html_ids = set(re.findall(r'id="([^"]+)"', HTML))
    referenced_ids = set(re.findall(r"getElementById\('([^']+)'\)", JS))
    referenced_ids |= set(re.findall(r'getElementById\("([^"]+)"\)', JS))
    dynamic_prefixes = ("gen-",)
    missing = {
        item for item in referenced_ids
        if item not in html_ids and not item.startswith(dynamic_prefixes)
    }
    assert missing == set()


def test_inline_onclick_functions_exist():
    onclick_calls = re.findall(r'onclick="([a-zA-Z_$][\w$]*)\(', HTML)
    function_names = set(re.findall(r"\b(?:async\s+)?function\s+([a-zA-Z_$][\w$]*)\s*\(", JS))
    missing = {name for name in onclick_calls if name not in function_names}
    assert missing == set()


def test_mode_tabs_have_matching_panels():
    modes = set(re.findall(r'data-gen-mode="([^"]+)"', HTML))
    html_ids = set(re.findall(r'id="([^"]+)"', HTML))
    assert {f"gen-{mode}-mode" for mode in modes} <= html_ids


def test_required_selects_have_options():
    for select_id in [
        "preview-count",
        "send-type-filter",
        "send-device-filter",
        "send-sort",
        "test-type-filter",
        "test-device-filter",
        "test-level-filter",
        "test-sort",
        "template-log-type",
        "template-device-type",
        "template-level",
        "transport-protocol",
    ]:
        match = re.search(
            rf'<select[^>]+id="{select_id}"[^>]*>(.*?)</select>',
            HTML,
            flags=re.S,
        )
        assert match, f"missing select {select_id}"
        assert "<option" in match.group(1), f"select {select_id} has no options"
