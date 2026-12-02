import json
from pathlib import Path

from marc import validate_disclosure

ROOT = Path(__file__).parents[1]


def test_a2a_lifecycle_fixture_preserves_object_associations() -> None:
    fixture = json.loads(
        (ROOT / "interoperability" / "a2a-marc-disclosure-lifecycle.json").read_text(
            encoding="utf-8"
        )
    )

    assert fixture["task"]["marc_disclosure"] is None

    objects = {item["id"]: item for item in fixture["objects"]}
    for item in objects.values():
        result = validate_disclosure(item["marc_disclosure"])
        assert result.valid, f"{item['id']}: {result.errors}"

    for expected in fixture["expected_associations"]:
        item = objects[expected["object_id"]]
        assert item["carrier_object"] == expected["carrier_object"]
        assert (
            item["marc_disclosure"]["selected_action"]
            == expected["selected_action"]
        )

    assert objects["message-clarify"]["carrier_object"] == "Message"
    assert objects["message-retrieve"]["carrier_object"] == "Message"
    assert objects["artifact-answer"]["carrier_object"] == "Artifact"
