import json
from pathlib import Path

from marc import validate_disclosure

ROOT = Path(__file__).parents[1]


def test_disclosure_vectors_match_declared_and_canonical_results() -> None:
    vectors = json.loads(
        (ROOT / "interoperability" / "disclosure-vectors.json").read_text(
            encoding="utf-8"
        )
    )
    expected = json.loads(
        (ROOT / "interoperability" / "disclosure-expected-results.json").read_text(
            encoding="utf-8"
        )
    )

    observed = []
    for vector in vectors:
        result = validate_disclosure(vector["record"])
        assert result.as_dict() == {
            "valid": vector["expected_valid"],
            "errors": vector["expected_errors"],
            "warnings": vector["expected_warnings"],
        }, vector["name"]
        observed.append({"name": vector["name"], **result.as_dict()})

    assert observed == expected
