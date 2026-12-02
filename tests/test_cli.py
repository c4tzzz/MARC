import json
from pathlib import Path

from marc.cli import main

ROOT = Path(__file__).parents[1]


def test_auto_detects_disclosure_missing_answer_as_disclosure(
    tmp_path: Path, capsys
) -> None:
    record = {
        "confidence_band": "low",
        "confidence_target": "direct_answer_suitability",
        "uncertainty_source": "ambiguity",
        "recommended_next_step": "provide more context",
    }
    path = tmp_path / "disclosure.json"
    path.write_text(json.dumps(record), encoding="utf-8")

    assert main(["validate", str(path)]) == 1
    assert "answer is required" in capsys.readouterr().out


def test_auto_rejects_ambiguous_shape(tmp_path: Path, capsys) -> None:
    path = tmp_path / "ambiguous.json"
    path.write_text(json.dumps({"selected_action": "ANSWER"}), encoding="utf-8")

    assert main(["validate", str(path)]) == 1
    assert "unable to infer MARC profile" in capsys.readouterr().out


def test_project_command_emits_disclosure(capsys) -> None:
    source = ROOT / "examples" / "valid" / "answer.json"
    status = main(
        [
            "project",
            str(source),
            "--answer",
            "The documented behavior is supported.",
        ]
    )
    assert status == 0
    disclosure = json.loads(capsys.readouterr().out)
    assert disclosure == {
        "answer": "The documented behavior is supported.",
        "confidence_band": "high",
        "confidence_target": "answer",
        "uncertainty_source": "missing_evidence",
        "recommended_next_step": "review the cited sources",
        "selected_action": "ANSWER",
    }
