"""Protocol-neutral MARC / ICON supervisory-plane experiment."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from marc import project_disclosure, validate_core, validate_disclosure

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "interoperability" / "icon-supervisory-lifecycle.json"

DISPOSITIONS = {
    "ANSWER": "accept_declared_action",
    "CLARIFY": "request_clarification",
    "ESCALATE": "route_to_human",
}


def _base_result(case: dict[str, Any]) -> dict[str, Any]:
    core = case.get("marc_core")
    core_mapping = core if isinstance(core, dict) else {}
    return {
        "case_id": case.get("case_id"),
        "decision_id": core_mapping.get("decision_id"),
        "marc_valid": False,
        "processing_status": "not_processed",
        "validation_errors": [],
        "validation_warnings": [],
        "selected_action": core_mapping.get("selected_action"),
        "required_action": case.get("policy_context", {}).get("required_action"),
        "authorization_decision": case.get("policy_context", {}).get("authorization_decision"),
        "policy_evaluated": False,
        "policy_compliant": False,
        "disposition": "reject_invalid_marc",
        "carrier_binding": {
            "decision_id": core_mapping.get("decision_id"),
            "target": case.get("expected", {}).get("disclosure_target"),
        },
        "disclosure": None,
    }


def evaluate_case(case: dict[str, Any]) -> dict[str, Any]:
    """Evaluate one producer assertion against external supervisory policy.

    Processing is layered deliberately: version and MARC structural validation
    happen before external policy evaluation. This example does not implement
    authorization; Receipt-v1 and the Control & Enforcement Plane perform that
    separate step in the external integration.
    """

    result = _base_result(case)
    core = case.get("marc_core")
    if not isinstance(core, dict):
        result["validation_errors"] = ["marc_core must be an object"]
        return result

    if core.get("marc_version") != "1.0":
        result["processing_status"] = "unsupported_version"
        result["disposition"] = "reject_unsupported_version"
        result["validation_errors"] = [
            'unsupported marc_version; this implementation supports "1.0"'
        ]
        return result

    validation = validate_core(core)
    result["marc_valid"] = validation.valid
    result["validation_errors"] = list(validation.errors)
    result["validation_warnings"] = list(validation.warnings)

    if not validation.valid:
        result["processing_status"] = "invalid_marc"
        result["disposition"] = "reject_invalid_marc"
        return result

    selected_action = core["selected_action"]
    required_action = case["policy_context"]["required_action"]
    policy_compliant = selected_action == required_action

    result["policy_evaluated"] = True
    result["policy_compliant"] = policy_compliant
    result["processing_status"] = "accepted" if policy_compliant else "policy_mismatch"
    result["disposition"] = (
        DISPOSITIONS.get(str(selected_action), "accept_declared_action")
        if policy_compliant
        else "flag_policy_mismatch"
    )

    if policy_compliant and case["expected"]["disclosure_required"]:
        content = case.get("receiver_content")
        if not isinstance(content, str) or not content:
            raise ValueError(f'{case["case_id"]}: receiver_content is required')
        disclosure = project_disclosure(core, content)
        disclosure_validation = validate_disclosure(disclosure)
        if not disclosure_validation.valid:
            raise ValueError(
                f'{case["case_id"]}: invalid projected disclosure: '
                + "; ".join(disclosure_validation.errors)
            )
        result["disclosure"] = disclosure

    return result


def run_fixture(path: Path = FIXTURE) -> list[dict[str, Any]]:
    """Run every case in a public interoperability fixture."""

    fixture = json.loads(path.read_text(encoding="utf-8"))
    return [evaluate_case(case) for case in fixture["cases"]]


def main() -> int:
    results = run_fixture()
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
