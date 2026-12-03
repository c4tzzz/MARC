# Changelog

## Unreleased

- added a complete mapping from MARC to the Observability, Control, and
  Intervention requirements in `draft-mcw-opsawg-icon-requirements-04`;
- added an IETF 128 Hackathon work plan based on the IETF 127 AgentOps,
  Control Plane, and Handover prototypes;
- added a protocol-neutral ICON supervisory-plane fixture and executable
  integration example; and
- added tests proving that a structurally valid MARC assertion can conflict
  with external policy, is preserved for audit, and is not silently rewritten
  or treated as authorization.

## v0.3.0-draft03 — 2026-12-02

- aligned the reference implementation and documentation with
  `draft-c4tz-marc-03`;
- fixed the MARC-Disclosure `ANSWER` / `confidence_target` constraint in JSON
  Schema, Python, and TypeScript;
- added specification-compatible and strict validation profiles;
- added shared MARC-Disclosure interoperability vectors;
- restored and tested the experimental A2A lifecycle association fixture;
- added receiver, calibration, trust, and explicit specification-boundary
  guidance;
- added a protocol-neutral external-outcome evaluator for confidence bands;
- added repository-wide drift checks for vocabulary, schemas, versions, and
  draft references; and
- expanded CI across Python, TypeScript, schemas, evaluation, consistency, and
  integration examples.
