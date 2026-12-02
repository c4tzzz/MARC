import json
from pathlib import Path

from marc import validate_core, validate_disclosure

ROOT = Path(__file__).parents[1]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_reference_length_is_warning_by_default_and_error_in_strict_mode() -> None:
    record = load(ROOT / "examples" / "valid" / "answer.json")
    record["recommended_next_step"] = "x" * 281

    default = validate_core(record)
    assert default.valid
    assert default.warnings == (
        "recommended_next_step exceeds the reference-profile maximum of 280 characters",
    )

    strict = validate_core(record, strict=True)
    assert not strict.valid
    assert strict.errors == (
        "recommended_next_step exceeds the reference-profile maximum of 280 characters",
    )


def test_nested_extensions_follow_the_same_policy() -> None:
    record = load(ROOT / "examples" / "valid" / "answer.json")
    record["uncertainty"]["vendor_signal"] = 0.2

    default = validate_core(record)
    assert default.valid
    assert default.warnings == (
        'extension field should use the "x_" prefix: uncertainty.vendor_signal',
    )

    strict = validate_core(record, strict=True)
    assert not strict.valid
    assert strict.errors == ("unknown field: uncertainty.vendor_signal",)


def test_disclosure_strict_mode_matches_core_extension_policy() -> None:
    disclosure = load(ROOT / "examples" / "disclosure" / "valid" / "answer.json")
    disclosure["vendor_context"] = "example"

    default = validate_disclosure(disclosure)
    assert default.valid
    assert default.warnings == (
        'extension field should use the "x_" prefix: vendor_context',
    )

    strict = validate_disclosure(disclosure, strict=True)
    assert not strict.valid
    assert strict.errors == ("unknown field: vendor_context",)
