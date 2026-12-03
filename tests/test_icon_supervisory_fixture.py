from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "interoperability" / "icon-supervisory-lifecycle.json"
EXAMPLE = ROOT / "integrations" / "icon-supervisory-plane" / "example.py"


def _load_example_module():
    spec = importlib.util.spec_from_file_location("icon_supervisory_example", EXAMPLE)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_icon_supervisory_fixture_matches_expected_results() -> None:
    module = _load_example_module()
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    results = {result["case_id"]: result for result in module.run_fixture(FIXTURE)}

    assert set(results) == {case["case_id"] for case in fixture["cases"]}

    for case in fixture["cases"]:
        result = results[case["case_id"]]
        expected = case["expected"]
        assert result["marc_valid"] is expected["marc_valid"]
        assert result["policy_compliant"] is expected["policy_compliant"]
        assert result["disposition"] == expected["disposition"]
        assert result["carrier_binding"]["decision_id"] == expected["bound_decision_id"]
        assert result["carrier_binding"]["target"] == expected["disclosure_target"]
        assert (result["disclosure"] is not None) is expected["disclosure_required"]


def test_policy_mismatch_does_not_rewrite_the_producer_assertion() -> None:
    module = _load_example_module()
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    bypass = next(
        case
        for case in fixture["cases"]
        if case["case_id"] == "detect-human-approval-bypass"
    )

    result = module.evaluate_case(bypass)

    assert result["marc_valid"] is True
    assert result["selected_action"] == "ANSWER"
    assert result["required_action"] == "ESCALATE"
    assert result["policy_compliant"] is False
    assert result["disposition"] == "flag_policy_mismatch"
    assert result["disclosure"] is None
