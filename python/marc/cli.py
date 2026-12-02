"""Command-line interface for validating and projecting MARC JSON records."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

from .disclosure import project_disclosure
from .validator import ValidationResult, validate_core, validate_disclosure

_CORE_MARKERS = frozenset(
    {
        "marc_version",
        "pre_capability",
        "uncertainty",
        "primary_source",
        "remediability",
        "post_answer_confidence",
    }
)
_DISCLOSURE_MARKERS = frozenset({"answer", "uncertainty_source"})


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="marc",
        description="Validate MARC records and project MARC-Core to MARC-Disclosure",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate", help="validate a JSON record")
    validate.add_argument("path", type=Path, help="path to a MARC JSON object")
    validate.add_argument(
        "--profile",
        choices=("auto", "core", "disclosure"),
        default="auto",
        help="record profile (default: infer from fields)",
    )
    validate.add_argument(
        "--json", action="store_true", help="emit the structured validation result"
    )

    project = subparsers.add_parser(
        "project", help="project a valid MARC-Core record to MARC-Disclosure"
    )
    project.add_argument("path", type=Path, help="path to a MARC-Core JSON object")
    answer = project.add_mutually_exclusive_group(required=True)
    answer.add_argument("--answer", help="user-visible content for the disclosure")
    answer.add_argument(
        "--answer-file",
        type=Path,
        help="UTF-8 file containing user-visible content",
    )
    project.add_argument(
        "--omit-selected-action",
        action="store_true",
        help="omit the optional selected_action field",
    )
    return parser


def _load(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _infer_profile(record: object) -> str | None:
    if not isinstance(record, dict):
        return None

    fields = set(record)
    core = bool(fields & _CORE_MARKERS)
    disclosure = bool(fields & _DISCLOSURE_MARKERS)
    if core and not disclosure:
        return "core"
    if disclosure and not core:
        return "disclosure"
    return None


def _validate(record: object, profile: str) -> ValidationResult:
    if profile == "core":
        return validate_core(record)
    if profile == "disclosure":
        return validate_disclosure(record)

    inferred = _infer_profile(record)
    if inferred == "core":
        return validate_core(record)
    if inferred == "disclosure":
        return validate_disclosure(record)
    if not isinstance(record, dict):
        return ValidationResult(errors=("record must be an object",))
    return ValidationResult(
        errors=(
            "unable to infer MARC profile; use --profile core or --profile disclosure",
        )
    )


def _print_human(result: ValidationResult) -> None:
    print("VALID" if result.valid else "INVALID")
    if result.errors:
        for error in result.errors:
            print(f"- {error}")
    if result.warnings:
        print("WARNINGS")
        for warning in result.warnings:
            print(f"- {warning}")


def _read_answer(args: argparse.Namespace) -> str:
    if args.answer is not None:
        return args.answer
    assert args.answer_file is not None
    return args.answer_file.read_text(encoding="utf-8").rstrip("\n")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit status."""

    args = _parser().parse_args(argv)
    try:
        record = _load(args.path)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    if args.command == "validate":
        result = _validate(record, args.profile)
        if args.json:
            print(json.dumps(result.as_dict(), indent=2))
        else:
            _print_human(result)
        return 0 if result.valid else 1

    try:
        answer = _read_answer(args)
        disclosure = project_disclosure(
            record,
            answer,
            include_selected_action=not args.omit_selected_action,
        )
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(json.dumps(disclosure, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
