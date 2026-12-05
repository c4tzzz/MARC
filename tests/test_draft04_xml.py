from __future__ import annotations

import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT_DIR = ROOT / "draft"
DRAFT = DRAFT_DIR / "draft-c4tz-marc-04.xml"
BUILD = DRAFT_DIR / "build.py"


def _build(tmp_path: Path) -> ET.Element:
    spec = importlib.util.spec_from_file_location("draft04_build", BUILD)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    output = tmp_path / "draft-c4tz-marc-04.expanded.xml"
    module.build(DRAFT, output)
    return ET.parse(output).getroot()


def test_draft04_xml_is_well_formed_and_identified(tmp_path: Path) -> None:
    root = _build(tmp_path)
    assert root.attrib["docName"] == "draft-c4tz-marc-04"
    assert root.attrib["category"] == "exp"
    assert root.attrib["submissionType"] == "independent"


def test_draft04_uses_real_author_name_and_required_sections(tmp_path: Path) -> None:
    root = _build(tmp_path)
    author = root.find("./front/author")
    assert author is not None
    assert author.attrib["fullname"] == "Anton Maurette"
    assert author.attrib["surname"] == "Maurette"

    anchors = {element.attrib["anchor"] for element in root.iter() if "anchor" in element.attrib}
    assert "sec-producer-and-receiver-roles" in anchors
    assert "sec-receiver-processing" in anchors
    assert "appendix-changes-from-03" in anchors
