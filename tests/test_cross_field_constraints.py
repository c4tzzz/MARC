import copy
import json
from pathlib import Path

import pytest

from marc import validate_core

ROOT = Path(__file__).parents[1]


def load_example(name: str) -> dict:
    return json.loads(
        (ROOT / "examples" / "valid" / name).read_text(encoding="utf-8")
    )


def test_answer_requires_present_non_null_confidence() -> None:
    record = load_example("answer.json")
    del record["post_answer_confidence"]
    result = validate_core(record)
    assert not result.valid
    assert result.errors == ("post_answer_confidence must be non-null for ANSWER",)


def test_answer_requires_answer_confidence_target() -> None:
    record = load_example("answer.json")
    record["confidence_target"] = "direct_answer_suitability"
    result = validate_core(record)
    assert not result.valid
    assert result.errors == ('confidence_target must be "answer" for ANSWER',)


@pytest.mark.parametrize(
    "filename,wrong_remediability,warning",
    [
        ("clarify.json", "none", 'remediability should be "user_clarification" for CLARIFY'),
        ("retrieve.json", "none", 'remediability should be "retrieval" for RETRIEVE'),
        ("tool.json", "none", 'remediability should be "tool" for TOOL'),
        ("escalate.json", "none", 'remediability should be "human" for ESCALATE'),
        ("abstain.json", "human", 'remediability should be "none" for ABSTAIN'),
    ],
)
def test_should_mismatch_is_warning_not_error(
    filename: str, wrong_remediability: str, warning: str
) -> None:
    record = load_example(filename)
    record["remediability"] = wrong_remediability
    result = validate_core(record)
    assert result.valid
    assert result.errors == ()
    assert result.warnings == (warning,)


def test_private_x_extension_is_accepted_without_warning() -> None:
    record = load_example("answer.json")
    record["x_deployment_trace"] = {"opaque": True}
    result = validate_core(record)
    assert result.valid
    assert result.warnings == ()


def test_non_prefixed_extension_is_warning_by_default_and_error_in_strict_mode() -> None:
    record = copy.deepcopy(load_example("answer.json"))
    record["future_field"] = True

    default = validate_core(record)
    assert default.valid
    assert default.warnings == (
        'extension field should use the "x_" prefix: future_field',
    )

    strict = validate_core(record, strict=True)
    assert not strict.valid
    assert "unknown field: future_field" in strict.errors


def test_reference_integrity_conditions_are_warnings_not_new_protocol_errors() -> None:
    record = load_example("answer.json")
    record["secondary_source"] = record["primary_source"]
    record["parent_decision_id"] = record["decision_id"]
    record["iteration"] = 4
    record["max_iterations"] = 2

    result = validate_core(record)
    assert result.valid
    assert result.warnings == (
        "secondary_source should differ from primary_source",
        "parent_decision_id should differ from decision_id",
        "iteration exceeds max_iterations",
    )
