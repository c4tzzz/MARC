import json
from pathlib import Path

from jsonschema import Draft202012Validator

from marc import validate_disclosure

ROOT = Path(__file__).parents[1]


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def test_valid_disclosure_examples_pass_validator_and_schema() -> None:
    schema = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-disclosure.schema.json")
    )
    paths = sorted((ROOT / "examples" / "disclosure" / "valid").glob("*.json"))
    assert paths

    for path in paths:
        record = load_json(path)
        result = validate_disclosure(record)
        assert result.valid, f"{path.name}: {result.errors}"
        assert not list(schema.iter_errors(record)), path.name


def test_invalid_disclosure_examples_fail_validator_and_schema() -> None:
    schema = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-disclosure.schema.json")
    )
    paths = sorted((ROOT / "examples" / "disclosure" / "invalid").glob("*.json"))
    assert paths

    for path in paths:
        record = load_json(path)
        result = validate_disclosure(record)
        assert not result.valid, path.name
        assert not schema.is_valid(record), path.name
