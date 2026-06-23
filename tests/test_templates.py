import json
from pathlib import Path

V1_DIR = Path(__file__).parent.parent / "v1"
TEMPLATES_DIR = V1_DIR / "templates"
OPTIONS_DIR = V1_DIR / "options"

REQUIRED_TEMPLATE_KEYS = [
    "schemaVersion",
    "expenseType",
    "slug",
    "staticSection",
    "variableSection",
    "receiptJsonTemplate",
]


def test_index_is_valid_json():
    with (V1_DIR / "index.json").open(encoding="utf-8") as f:
        json.load(f)


def test_fragments_is_valid_json():
    with (V1_DIR / "fragments.json").open(encoding="utf-8") as f:
        json.load(f)


def test_all_templates_are_valid_json():
    files = list(TEMPLATES_DIR.glob("*.json"))
    assert files, "no template files found"
    for path in files:
        with path.open(encoding="utf-8") as f:
            json.load(f)


def test_all_templates_have_required_keys():
    for path in TEMPLATES_DIR.glob("*.json"):
        with path.open(encoding="utf-8") as f:
            template = json.load(f)
        for key in REQUIRED_TEMPLATE_KEYS:
            assert key in template, f"{path.name} missing key: {key}"


def test_all_options_are_valid_json():
    files = list(OPTIONS_DIR.glob("*.json"))
    assert files, "no option files found"
    for path in files:
        with path.open(encoding="utf-8") as f:
            json.load(f)


def test_index_lists_every_template_file():
    with (V1_DIR / "index.json").open(encoding="utf-8") as f:
        index = json.load(f)
    indexed_paths = {entry["path"] for entry in index["templates"]}
    actual_paths = {f"templates/{p.name}" for p in TEMPLATES_DIR.glob("*.json")}
    assert indexed_paths == actual_paths
