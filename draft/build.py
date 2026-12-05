#!/usr/bin/env python3
"""Expand XInclude fragments into one submission-ready RFCXML file."""
from __future__ import annotations
import argparse
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.etree import ElementInclude

def build(source: Path, output: Path) -> None:
    tree = ET.parse(source)
    ElementInclude.include(tree.getroot(), base_url=str(source.resolve()), max_depth=100)
    ET.indent(tree, space="  ")
    output.parent.mkdir(parents=True, exist_ok=True)
    tree.write(output, encoding="UTF-8", xml_declaration=True)

def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path(__file__).with_name("draft-c4tz-marc-04.xml"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("draft-c4tz-marc-04.expanded.xml"))
    args=parser.parse_args()
    build(args.source,args.output)
    print(args.output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
