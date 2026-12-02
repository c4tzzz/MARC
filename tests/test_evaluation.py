import copy
import json
from pathlib import Path

from marc import evaluate_observations

ROOT = Path(__file__).parents[1]


def load_dataset() -> dict:
    return json.loads(
        (ROOT / "evaluation" / "example-observations.json").read_text(
            encoding="utf-8"
        )
    )


def test_example_dataset_reports_group_rates_and_monotonicity() -> None:
    result = evaluate_observations(load_dataset())
    assert result.valid, result.errors
    assert result.groups == (
        {
            "confidence_target": "answer",
            "confidence_band": "low",
            "observations": 2,
            "successful": 0,
            "observed_success_rate": 0.0,
        },
        {
            "confidence_target": "answer",
            "confidence_band": "medium",
            "observations": 2,
            "successful": 1,
            "observed_success_rate": 0.5,
        },
        {
            "confidence_target": "answer",
            "confidence_band": "high",
            "observations": 2,
            "successful": 2,
            "observed_success_rate": 1.0,
        },
    )
    answer = next(
        item for item in result.monotonicity if item["confidence_target"] == "answer"
    )
    assert answer == {
        "confidence_target": "answer",
        "complete": True,
        "non_decreasing": True,
    }


def test_outcome_target_must_match_disclosure_target() -> None:
    dataset = load_dataset()
    dataset["observations"][0]["observed_outcome"]["target"] = "action_suitability"
    result = evaluate_observations(dataset)
    assert not result.valid
    assert any("must match disclosure confidence_target" in error for error in result.errors)


def test_duplicate_observation_ids_are_rejected() -> None:
    dataset = load_dataset()
    dataset["observations"][1]["observation_id"] = dataset["observations"][0][
        "observation_id"
    ]
    result = evaluate_observations(dataset)
    assert not result.valid
    assert any("must be unique" in error for error in result.errors)


def test_invalid_disclosure_is_not_aggregated() -> None:
    dataset = copy.deepcopy(load_dataset())
    dataset["observations"][0]["disclosure"]["confidence_target"] = (
        "direct_answer_suitability"
    )
    result = evaluate_observations(dataset)
    assert not result.valid
    assert any('confidence_target must be "answer"' in error for error in result.errors)
