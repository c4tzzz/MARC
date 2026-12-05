#!/usr/bin/env python3
"""Fail when repository artifacts drift from spec/marc-1.0.json."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON_ROOT = ROOT / "python"
if str(PYTHON_ROOT) not in sys.path:
    sys.path.insert(0, str(PYTHON_ROOT))

from marc import __version__  # noqa: E402
from marc.validator import (  # noqa: E402
    ACTION_REMEDIABILITY,
    CONFIDENCE_BANDS,
    CONFIDENCE_TARGETS,
    CORE_REQUIRED,
    DISCLOSURE_REQUIRED,
    REFERENCE_LIMITS,
    REMEDIABILITIES,
    SELECTED_ACTIONS,
    UNCERTAINTY_SOURCES,
)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def parse_ts_array(source: str, name: str) -> list[str]:
    match = re.search(
        rf"export const {re.escape(name)} = \[(.*?)\] as const;",
        source,
        flags=re.DOTALL,
    )
    if match is None:
        raise ValueError(f"cannot find TypeScript constant {name}")
    return re.findall(r'"([^"]+)"', match.group(1))


def parse_ts_object(source: str, name: str) -> dict[str, str | int]:
    match = re.search(
        rf"const {re.escape(name)}:.*?= \{{(.*?)\}};",
        source,
        flags=re.DOTALL,
    )
    if match is None:
        raise ValueError(f"cannot find TypeScript object {name}")
    result: dict[str, str | int] = {}
    for key, quoted, number in re.findall(
        r'([A-Za-z_][A-Za-z0-9_]*):\s*(?:"([^"]+)"|(\d+))',
        match.group(1),
    ):
        result[key] = quoted if quoted else int(number)
    return result


def allows_working_draft_revision(relative: Path, explicit: str) -> bool:
    """Allow the unpublished next revision only in its review material."""

    if explicit != "draft-c4tz-marc-04":
        return False
    if relative.parts and relative.parts[0] == "draft":
        return True
    return relative.as_posix() in {
        ".github/workflows/test.yml",
        "docs/ise-review-response-matrix.md",
        "docs/ietf-128-hackathon-plan.md",
        "tests/test_draft04_xml.py",
        "tools/check_repository_consistency.py",
    }


def main() -> int:
    failures: list[str] = []
    spec = load_json(ROOT / "spec" / "marc-1.0.json")

    python_values = {
        "uncertainty_sources": list(UNCERTAINTY_SOURCES),
        "remediabilities": list(REMEDIABILITIES),
        "selected_actions": list(SELECTED_ACTIONS),
        "confidence_bands": list(CONFIDENCE_BANDS),
        "confidence_targets": list(CONFIDENCE_TARGETS),
        "core_required": list(CORE_REQUIRED),
        "disclosure_required": list(DISCLOSURE_REQUIRED),
        "action_remediability_recommendations": ACTION_REMEDIABILITY,
        "reference_profile_limits": REFERENCE_LIMITS,
    }
    for key, observed in python_values.items():
        if observed != spec[key]:
            fail(f"Python {key} differs from spec/marc-1.0.json", failures)

    ts = (ROOT / "typescript" / "src" / "types.ts").read_text(encoding="utf-8")
    ts_names = {
        "uncertainty_sources": "uncertaintySources",
        "remediabilities": "remediabilities",
        "selected_actions": "selectedActions",
        "confidence_bands": "confidenceBands",
        "confidence_targets": "confidenceTargets",
    }
    for key, name in ts_names.items():
        try:
            observed = parse_ts_array(ts, name)
        except ValueError as error:
            fail(str(error), failures)
            continue
        if observed != spec[key]:
            fail(f"TypeScript {name} differs from spec/marc-1.0.json", failures)

    ts_validator = (ROOT / "typescript" / "src" / "validator.ts").read_text(
        encoding="utf-8"
    )
    for object_name, spec_key in (
        ("actionRemediability", "action_remediability_recommendations"),
        ("referenceLimits", "reference_profile_limits"),
    ):
        try:
            observed = parse_ts_object(ts_validator, object_name)
        except ValueError as error:
            fail(str(error), failures)
            continue
        if observed != spec[spec_key]:
            fail(f"TypeScript {object_name} differs from spec[spec_key]", failures)

    core = load_json(ROOT / "schemas" / "marc-core.schema.json")
    disclosure = load_json(ROOT / "schemas" / "marc-disclosure.schema.json")
    strict_core = load_json(ROOT / "schemas" / "strict" / "marc-core.strict.schema.json")
    strict_disclosure = load_json(ROOT / "schemas" / "strict" / "marc-disclosure.strict.schema.json")

    schema_checks = [
        (core["properties"]["marc_version"].get("const"), spec["marc_version"], "core version"),
        (core.get("required"), spec["core_required"], "core required fields"),
        (disclosure.get("required"), spec["disclosure_required"], "disclosure required fields"),
        (core["properties"]["primary_source"].get("enum"), spec["uncertainty_sources"], "core uncertainty sources"),
        (core["properties"]["remediability"].get("enum"), spec["remediabilities"], "core remediabilities"),
        (core["properties"]["selected_action"].get("enum"), spec["selected_actions"], "core actions"),
        (core["properties"]["confidence_band"].get("enum"), spec["confidence_bands"], "core confidence bands"),
        (core["properties"]["confidence_target"].get("enum"), spec["confidence_targets"], "core confidence targets"),
        (disclosure["properties"]["selected_action"].get("enum"), spec["selected_actions"], "disclosure actions"),
    ]
    for observed, expected, label in schema_checks:
        if observed != expected:
            fail(f"Schema {label} differs from spec/marc-1.0.json", failures)

    for field, maximum in spec["reference_profile_limits"].items():
        target = strict_disclosure["properties"][field] if field == "recommended_next_step" else strict_core["properties"][field]
        if target.get("maxLength") != maximum:
            fail(f"Strict schema limit for {field} is not {maximum}", failures)

    if core.get("additionalProperties") is not True:
        fail("Base Core schema must permit private extensions", failures)
    if disclosure.get("additionalProperties") is not True:
        fail("Base Disclosure schema must permit private extensions", failures)
    if strict_core.get("additionalProperties") is not False:
        fail("Strict Core schema must reject unknown non-x_ fields", failures)
    if strict_disclosure.get("additionalProperties") is not False:
        fail("Strict Disclosure schema must reject unknown non-x_ fields", failures)

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    package = load_json(ROOT / "package.json")
    lock = load_json(ROOT / "package-lock.json")
    version = spec["implementation_version"]
    versions = {
        "python module": __version__,
        "pyproject": pyproject["project"]["version"],
        "package.json": package["version"],
        "package-lock root": lock["version"],
        "package-lock package": lock["packages"][""]["version"],
    }
    for label, observed in versions.items():
        if observed != version:
            fail(f"{label} version {observed!r} differs from {version!r}", failures)

    expected_draft = spec["draft"]
    text_suffixes = {".md", ".py", ".ts", ".json", ".toml", ".yml", ".yaml"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix not in text_suffixes:
            continue
        relative = path.relative_to(ROOT)
        content = path.read_text(encoding="utf-8")
        stale_draft = "draft-c4tz-marc-" + "02"
        if stale_draft in content:
            fail(f"stale draft-02 reference in {relative}", failures)
        if path.name != "marc-1.0.json" and "draft-c4tz-marc" in content:
            for explicit in re.findall(r"draft-c4tz-marc-\d{2}", content):
                if explicit != expected_draft and not allows_working_draft_revision(relative, explicit):
                    fail(f"unexpected draft revision {explicit} in {relative}", failures)

    issue_template = (ROOT / ".github" / "ISSUE_TEMPLATE" / "specification-ambiguity.yml").read_text(encoding="utf-8")
    if expected_draft not in issue_template:
        fail("specification ambiguity template does not name the current draft", failures)

    if failures:
        for message in failures:
            print(f"ERROR: {message}")
        return 1
    print("Repository consistency checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
