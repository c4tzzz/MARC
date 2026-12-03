# MARC reference implementation

Reference implementation and interoperability test suite for
[`draft-c4tz-marc-03`](https://datatracker.ietf.org/doc/draft-c4tz-marc/03/),
**MARC: A Control and Uncertainty Disclosure Profile for Generative Models and
Agents**. The Internet-Draft has intended status **Experimental** and remains
the specification source.

## The problem MARC addresses

A host controller can decide to `ANSWER`, `CLARIFY`, `RETRIEVE`, use a `TOOL`,
`DELIBERATE`, `ABSTAIN`, or `ESCALATE`. Without a shared representation, another
component cannot reliably determine what was selected, what uncertainty drove
the decision, what a confidence band refers to, or what should happen next.

MARC gives that decision-point assertion a small machine-readable form:

```text
host assertion -> MARC-Core -> validation -> MARC-Disclosure -> receiver
```

**MARC does not calculate confidence, detect safety, or choose an action.** The
host supplies those assertions using its own documented method and context. A
valid MARC object is an assertion, not proof that the action, score, policy
decision, or answer is correct.

This repository:

- validates MARC-Core and MARC-Disclosure objects;
- projects a valid MARC-Core record into the smaller disclosure form;
- provides specification-compatible and strict JSON Schemas;
- supplies common vectors for independent implementations;
- tests carrier-object association with an experimental A2A lifecycle;
- tests separation between MARC telemetry and external ICON supervisory policy;
  and
- includes a protocol-neutral evaluator for declared confidence bands.

## Install and use

For a pinned installation from GitHub:

```bash
python -m pip install \
  "marc-reference @ git+https://github.com/c4tzzz/MARC.git@v0.3.0-draft03"
```

Validate and project:

```bash
marc validate --profile core examples/valid/answer.json
marc project examples/valid/answer.json \
  --answer "The documented behavior is supported."
```

Python:

```python
from marc import project_disclosure, validate_core, validate_disclosure

result = validate_core(core_record)
if not result.valid:
    raise ValueError(result.errors)

disclosure = project_disclosure(
    core_record,
    "The documented behavior is supported.",
)
assert validate_disclosure(disclosure).valid
```

The TypeScript implementation is a second reference and cross-language test
implementation. It is intentionally not published as an npm package while the
Experimental draft is evolving.

## Validation modes

Default validation enforces mechanically checkable `MUST`/`MUST NOT`
requirements from draft-03. It accepts private extensions and reports a warning
when an unrecognized extension does not use the recommended `x_` prefix.

```bash
marc validate --profile core record.json
```

The optional strict reference profile rejects non-`x_` unknown fields and
enforces local identifier and text-size limits:

```bash
marc validate --profile core --strict record.json
```

The strict limits are deployment aids, not additional MARC protocol
requirements. Matching schema files are under [`schemas/strict/`](schemas/strict/).

Both validators return:

```json
{
  "valid": true,
  "errors": [],
  "warnings": []
}
```

For both MARC-Core and a MARC-Disclosure exposing `selected_action`, `ANSWER`
requires `confidence_target: "answer"`.

## External evaluation

MARC makes a declaration stable and machine-readable; it does not make the
declaration trustworthy. A separate evaluator can compare declared bands with
observed outcomes:

```bash
marc evaluate evaluation/example-observations.json
marc evaluate evaluation/example-observations.json --json
```

The evaluator reports empirical success rates by confidence target and band. It
does not assign universal numerical meanings to `low`, `medium`, or `high` and
does not by itself certify calibration. See [evaluation guidance](docs/evaluation.md).

## Interoperability material

- [`interoperability/vectors.json`](interoperability/vectors.json) — MARC-Core
  compatibility vectors;
- [`interoperability/disclosure-vectors.json`](interoperability/disclosure-vectors.json)
  — MARC-Disclosure vectors;
- [`interoperability/a2a-marc-disclosure-lifecycle.json`](interoperability/a2a-marc-disclosure-lifecycle.json)
  — experimental A2A object-association fixture; and
- [`interoperability/icon-supervisory-lifecycle.json`](interoperability/icon-supervisory-lifecycle.json)
  — experimental ICON supervisory-plane policy-separation fixture.

The A2A and ICON fixtures are implementation experiments. They do not claim
adoption by either project. The ICON fixture deliberately keeps external policy
and authorization authoritative: a valid MARC assertion can still be rejected
as policy-inconsistent.

See the [ICON requirements mapping](docs/icon-requirements-mapping.md) and the
[IETF 128 Hackathon plan](docs/ietf-128-hackathon-plan.md).

## Development

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
npm ci
python -m pytest
npm run build
npm test
python tools/check_repository_consistency.py
```

CI checks schemas, examples, validation modes, shared vectors, Python/TypeScript
agreement, the A2A and ICON fixtures, the evaluator, repository-version
consistency, and integration examples.

## Repository map

- [`spec/`](spec/) — canonical repository vocabulary and release metadata;
- [`schemas/`](schemas/) — specification-compatible and strict JSON Schemas;
- [`python/marc/`](python/marc/) — Python API, CLI, projection, and evaluator;
- [`typescript/src/`](typescript/src/) — TypeScript reference implementation;
- [`examples/`](examples/) — positive and negative records;
- [`evaluation/`](evaluation/) — external-observation schema and example;
- [`interoperability/`](interoperability/) — common vectors and experimental
  carrier/supervisory fixtures;
- [`integrations/`](integrations/) — small protocol-boundary examples; and
- [`docs/`](docs/) — implementation, receiver, calibration, trust, scope, ICON,
  and Hackathon guidance.

## Trust, security, and scope

MARC does not provide emitter identity, authentication, authorization,
confidentiality, integrity, replay protection, provenance, calibration, or task
execution. A carrier or deployment supplies the protections it requires.

Read:

- [receiver processing](docs/receiver-processing.md);
- [calibration context](docs/calibration.md);
- [trust model](docs/trust-model.md);
- [draft-03 implementation boundaries](docs/specification-boundaries.md); and
- [security policy](SECURITY.md).

## Contributing

Independent validators, carrier mappings, supervisory-plane experiments,
evaluation results, and compatibility reports are first-class contributions.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

The reference implementation is available under the [MIT License](LICENSE).
The Internet-Draft has its own copyright and legal notices.
