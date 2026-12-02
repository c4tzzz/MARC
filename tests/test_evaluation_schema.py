import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).parents[1]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_evaluation_schema_accepts_example_dataset() -> None:
    schema = load(ROOT / "evaluation" / "observations.schema.json")
    resolved = copy.deepcopy(schema)
    resolved["properties"]["observations"]["items"]["properties"]["disclosure"] = load(
        ROOT / "schemas" / "marc-disclosure.schema.json"
    )
    validator = Draft202012Validator(resolved)
    errors = list(
        validator.iter_errors(load(ROOT / "evaluation" / "example-observations.json"))
    )
    assert not errors, [error.message for error in errors]
