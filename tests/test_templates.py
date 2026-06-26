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


def test_carbon_emission_templates_use_context_specific_options():
    expected = {
        "airfare.json": ("Economy", "../options/carbon-emission-types-airfare.json"),
        "airfare-international.json": ("Economy", "../options/carbon-emission-types-airfare.json"),
        "airfare-to-and-in-us.json": ("Economy", "../options/carbon-emission-types-airfare.json"),
        "canadian-km-adjustment.json": ("Hybrid", "../options/carbon-emission-types-vehicle.json"),
        "car-rental.json": ("Hybrid", "../options/carbon-emission-types-vehicle.json"),
        "car-rental-30-days.json": ("Hybrid", "../options/carbon-emission-types-vehicle.json"),
        "fuel.json": ("Petrol/ Gasoline", "../options/carbon-emission-types-vehicle.json"),
        "fuel-allowance.json": ("Petrol/ Gasoline", "../options/carbon-emission-types-vehicle.json"),
        "km-mileage.json": ("Hybrid", "../options/carbon-emission-types-vehicle.json"),
        "land-transportation.json": ("Bus", "../options/carbon-emission-types-transport.json"),
        "public-transport-allowance.json": ("Bus", "../options/carbon-emission-types-transport.json"),
    }

    for file_name, (default_value, options_ref) in expected.items():
        with (TEMPLATES_DIR / file_name).open(encoding="utf-8") as f:
            template = json.load(f)
        field = next(field for field in template["variableSection"]["fields"] if field["key"] == "carbon.emissionType")
        assert field["defaultValue"] == default_value
        assert field["optionsRef"] == options_ref
        assert template["receiptJsonTemplate"]["carbon"]["emissionType"] == default_value


def test_transport_carbon_options_are_available():
    with (OPTIONS_DIR / "carbon-emission-types-transport.json").open(encoding="utf-8") as f:
        options = json.load(f)

    assert options["values"] == [
        "Bus",
        "Metro, Light Rail, TRAM",
        "Taxi",
        "Train",
        "Hired/ Rental Bike",
        "Hired/ Rental e-bike",
        "Hired/ Rental e-scooter",
    ]
