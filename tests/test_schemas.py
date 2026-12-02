import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).parents[1]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_all_schemas_are_valid_draft_2020_12() -> None:
    paths = sorted((ROOT / "schemas").rglob("*.schema.json"))
    paths.append(ROOT / "evaluation" / "observations.schema.json")
    for path in paths:
        Draft202012Validator.check_schema(load_json(path))


def test_core_schemas_accept_positive_examples() -> None:
    base = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-core.schema.json")
    )
    strict = Draft202012Validator(
        load_json(ROOT / "schemas" / "strict" / "marc-core.strict.schema.json")
    )
    for path in sorted((ROOT / "examples" / "valid").glob("*.json")):
        record = load_json(path)
        assert base.is_valid(record), path.name
        assert strict.is_valid(record), path.name


def test_core_schemas_reject_negative_examples() -> None:
    base = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-core.schema.json")
    )
    strict = Draft202012Validator(
        load_json(ROOT / "schemas" / "strict" / "marc-core.strict.schema.json")
    )
    for path in sorted((ROOT / "examples" / "invalid").glob("*.json")):
        record = load_json(path)
        assert not base.is_valid(record), path.name
        assert not strict.is_valid(record), path.name


def test_disclosure_schemas_accept_positive_and_reject_negative_examples() -> None:
    base = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-disclosure.schema.json")
    )
    strict = Draft202012Validator(
        load_json(
            ROOT / "schemas" / "strict" / "marc-disclosure.strict.schema.json"
        )
    )
    for path in sorted((ROOT / "examples" / "disclosure" / "valid").glob("*.json")):
        record = load_json(path)
        assert base.is_valid(record), path.name
        assert strict.is_valid(record), path.name
    for path in sorted((ROOT / "examples" / "disclosure" / "invalid").glob("*.json")):
        record = load_json(path)
        assert not base.is_valid(record), path.name
        assert not strict.is_valid(record), path.name


def test_base_schema_allows_extensions_while_strict_schema_requires_x_prefix() -> None:
    record = load_json(ROOT / "examples" / "valid" / "answer.json")
    record["vendor_context"] = "example"
    base = Draft202012Validator(
        load_json(ROOT / "schemas" / "marc-core.schema.json")
    )
    strict = Draft202012Validator(
        load_json(ROOT / "schemas" / "strict" / "marc-core.strict.schema.json")
    )
    assert base.is_valid(record)
    assert not strict.is_valid(record)

    record.pop("vendor_context")
    record["x_vendor_context"] = "example"
    assert base.is_valid(record)
    assert strict.is_valid(record)
