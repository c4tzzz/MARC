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


def evaluate_case(case: dict[str, Any]) -> dict[str, Any]:
    """Evaluate one producer assertion against external supervisory policy."""

    core = case["marc_core"]
    validation = validate_core(core)
    selected_action = core.get("selected_action")
    required_action = case["policy_context"]["required_action"]
    policy_compliant = validation.valid and selected_action == required_action

    result: dict[str, Any] = {
        "case_id": case["case_id"],
        "decision_id": core.get("decision_id"),
        "marc_valid": validation.valid,
        "validation_errors": list(validation.errors),
        "validation_warnings": list(validation.warnings),
        "selected_action": selected_action,
        "required_action": required_action,
        "authorization_decision": case["policy_context"]["authorization_decision"],
        "policy_compliant": policy_compliant,
        "disposition": (
            DISPOSITIONS.get(str(selected_action), "accept_declared_action")
            if policy_compliant
            else "flag_policy_mismatch"
        ),
        "carrier_binding": {
            "decision_id": core.get("decision_id"),
            "target": case["expected"]["disclosure_target"],
        },
        "disclosure": None,
    }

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
    """Run every case in the public interoperability fixture."""

    fixture = json.loads(path.read_text(encoding="utf-8"))
    return [evaluate_case(case) for case in fixture["cases"]]


def main() -> int:
    results = run_fixture()
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
