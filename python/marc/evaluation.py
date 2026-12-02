"""Protocol-neutral evaluation of declared MARC confidence bands."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from .validator import CONFIDENCE_BANDS, CONFIDENCE_TARGETS, validate_disclosure


@dataclass(frozen=True, slots=True)
class EvaluationResult:
    """Result of validating and aggregating an observation dataset."""

    errors: tuple[str, ...]
    groups: tuple[dict[str, Any], ...]
    monotonicity: tuple[dict[str, Any], ...]

    @property
    def valid(self) -> bool:
        return not self.errors

    def as_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "errors": list(self.errors),
            "groups": list(self.groups),
            "monotonicity": list(self.monotonicity),
        }


def _non_empty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value)


def evaluate_observations(dataset: object, *, strict: bool = False) -> EvaluationResult:
    """Validate observations and summarize observed success by target and band.

    The function does not declare a producer calibrated. It reports empirical
    rates for the supplied sample and whether the observed rates are monotonic
    when all three bands are present for a target.
    """

    if not isinstance(dataset, Mapping):
        return EvaluationResult(("dataset must be an object",), (), ())

    errors: list[str] = []
    if dataset.get("dataset_version") != "1.0":
        errors.append('dataset_version must equal "1.0"')
    for field in ("producer_id", "task_family", "calibration_profile"):
        if not _non_empty_string(dataset.get(field)):
            errors.append(f"{field} must be a non-empty string")

    observations = dataset.get("observations")
    if not isinstance(observations, Sequence) or isinstance(
        observations, (str, bytes, bytearray)
    ):
        errors.append("observations must be an array")
        return EvaluationResult(tuple(errors), (), ())
    if not observations:
        errors.append("observations must not be empty")

    totals: dict[tuple[str, str], list[int]] = defaultdict(lambda: [0, 0])
    seen_ids: set[str] = set()

    for index, item in enumerate(observations):
        prefix = f"observations[{index}]"
        if not isinstance(item, Mapping):
            errors.append(f"{prefix} must be an object")
            continue

        observation_id = item.get("observation_id")
        if not _non_empty_string(observation_id):
            errors.append(f"{prefix}.observation_id must be a non-empty string")
        elif observation_id in seen_ids:
            errors.append(f"{prefix}.observation_id must be unique")
        else:
            seen_ids.add(observation_id)

        disclosure = item.get("disclosure")
        result = validate_disclosure(disclosure, strict=strict)
        for message in result.errors:
            errors.append(f"{prefix}.disclosure: {message}")

        outcome = item.get("observed_outcome")
        if not isinstance(outcome, Mapping):
            errors.append(f"{prefix}.observed_outcome must be an object")
            continue
        target = outcome.get("target")
        successful = outcome.get("successful")
        if target not in CONFIDENCE_TARGETS:
            errors.append(
                f"{prefix}.observed_outcome.target must be one of "
                + ", ".join(CONFIDENCE_TARGETS)
            )
        if not isinstance(successful, bool):
            errors.append(f"{prefix}.observed_outcome.successful must be boolean")

        if isinstance(disclosure, Mapping):
            disclosure_target = disclosure.get("confidence_target")
            band = disclosure.get("confidence_band")
            if target in CONFIDENCE_TARGETS and disclosure_target != target:
                errors.append(
                    f"{prefix}.observed_outcome.target must match disclosure confidence_target"
                )
            if (
                target in CONFIDENCE_TARGETS
                and band in CONFIDENCE_BANDS
                and isinstance(successful, bool)
                and result.valid
            ):
                bucket = totals[(str(target), str(band))]
                bucket[0] += 1
                bucket[1] += int(successful)

        association = item.get("association")
        if association is not None:
            if not isinstance(association, Mapping):
                errors.append(f"{prefix}.association must be an object")
            else:
                for field in ("object_type", "object_id"):
                    if not _non_empty_string(association.get(field)):
                        errors.append(
                            f"{prefix}.association.{field} must be a non-empty string"
                        )

    groups: list[dict[str, Any]] = []
    for target in CONFIDENCE_TARGETS:
        for band in CONFIDENCE_BANDS:
            count, successes = totals.get((target, band), [0, 0])
            if count:
                groups.append(
                    {
                        "confidence_target": target,
                        "confidence_band": band,
                        "observations": count,
                        "successful": successes,
                        "observed_success_rate": successes / count,
                    }
                )

    monotonicity: list[dict[str, Any]] = []
    for target in CONFIDENCE_TARGETS:
        rates: dict[str, float] = {}
        for band in CONFIDENCE_BANDS:
            count, successes = totals.get((target, band), [0, 0])
            if count:
                rates[band] = successes / count
        complete = all(band in rates for band in CONFIDENCE_BANDS)
        monotonicity.append(
            {
                "confidence_target": target,
                "complete": complete,
                "non_decreasing": (
                    rates["low"] <= rates["medium"] <= rates["high"]
                    if complete
                    else None
                ),
            }
        )

    return EvaluationResult(tuple(errors), tuple(groups), tuple(monotonicity))
