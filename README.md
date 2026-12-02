# MARC reference implementation

Reference implementation and interoperability tests for
[`draft-c4tz-marc-03`](https://datatracker.ietf.org/doc/draft-c4tz-marc/03/),
**MARC: A Control and Uncertainty Disclosure Profile for Generative Models and Agents**.
The Internet-Draft has intended status **Experimental** and remains the specification source.

## The precise problem MARC addresses

A controller may decide to `ANSWER`, `CLARIFY`, `RETRIEVE`, use a `TOOL`,
`DELIBERATE`, `ABSTAIN`, or `ESCALATE`. Without a shared representation, a
second component cannot reliably tell what was selected, what uncertainty drove
the decision, what a confidence band refers to, or what should happen next.

MARC gives that decision-point assertion a small, machine-readable shape:

```text
controller assertion -> MARC-Core -> validation -> MARC-Disclosure -> receiver
```

**MARC does not calculate confidence, detect safety, or choose an action.** The
host controller supplies those assertions using its own documented method and
context. This repository:

- validates MARC-Core and MARC-Disclosure JSON objects;
- projects a valid MARC-Core record into the smaller MARC-Disclosure form;
- supplies common vectors for independent implementations; and
- tests that disclosures remain associated with the intended carrier object.

A valid MARC object is an assertion, not proof that the action, confidence,
source, policy decision, or answer is correct.

## Minimal use

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .

marc validate --profile core examples/valid/answer.json
marc project examples/valid/answer.json \
  --answer "The documented behavior is supported."
```

The first command validates a MARC-Core record. The second validates the source
record and emits a MARC-Disclosure object without the internal numeric scores.

### Python API

```python
from marc import project_disclosure, validate_core, validate_disclosure

core_result = validate_core(core_record)
if not core_result.valid:
    raise ValueError(core_result.errors)

disclosure = project_disclosure(
    core_record,
    "The documented behavior is supported.",
)
assert validate_disclosure(disclosure).valid
```

### TypeScript API

```typescript
import {
  projectDisclosure,
  validateCore,
  validateDisclosure,
} from "./typescript/dist/index.js";

const coreResult = validateCore(coreRecord);
if (!coreResult.valid) throw new Error(coreResult.errors.join("; "));

const disclosure = projectDisclosure(
  coreRecord,
  "The documented behavior is supported.",
);
if (!validateDisclosure(disclosure).valid) throw new Error("invalid disclosure");
```

## Validation model

Both implementations return:

```json
{
  "valid": true,
  "errors": [],
  "warnings": []
}
```

- violations of mechanically checkable `MUST`/`MUST NOT` requirements are
  errors;
- supported `SHOULD` deviations are warnings;
- JSON Schemas are non-normative validation aids aligned with the same draft
  revision; and
- behavioral properties such as calibration, action quality, policy ordering,
  and loop termination require evidence outside structural validation.

In particular, when `selected_action` is `ANSWER`, both MARC-Core and a
MARC-Disclosure that exposes `selected_action` require
`confidence_target: "answer"`.

## Profiles and examples

- [`examples/valid/`](examples/valid/) — one MARC-Core example for each action;
- [`examples/invalid/`](examples/invalid/) — targeted invalid MARC-Core records;
- [`examples/disclosure/`](examples/disclosure/) — valid and invalid
  MARC-Disclosure examples;
- [`schemas/`](schemas/) — JSON Schema 2020-12 validation aids;
- [`interoperability/vectors.json`](interoperability/vectors.json) — MARC-Core
  compatibility vectors;
- [`interoperability/disclosure-vectors.json`](interoperability/disclosure-vectors.json)
  — MARC-Disclosure compatibility vectors.

The experimental A2A lifecycle mapping is documented separately in
[`docs/a2a-lifecycle-example.md`](docs/a2a-lifecycle-example.md). It is an
interop fixture, not an adopted or formal A2A extension.

## Development

```bash
python -m pip install -e ".[dev]"
npm ci
python -m pytest
npm run build
npm test
```

CI validates both schemas, every positive and negative example, the common
vectors, cross-language agreement, the A2A association fixture, and the small
integration examples.

## Repository map

- [`python/marc/`](python/marc/) — Python models, validators, projection, and CLI;
- [`typescript/src/`](typescript/src/) — equivalent TypeScript implementation;
- [`schemas/`](schemas/) — non-normative JSON Schema validation aids;
- [`interoperability/`](interoperability/) — language-neutral vectors and carrier fixtures;
- [`integrations/`](integrations/) — small boundary examples, not confidence estimators;
- [`docs/`](docs/) — architecture, implementation, mapping, trust, and interop guidance.

## Trust, security, and limitations

MARC does not provide emitter identity, authentication, authorization,
confidentiality, integrity, replay protection, provenance, calibration, or task
execution. A carrying protocol or deployment must provide the protections it
requires. Validate a record before using it for routing, automation, escalation,
or user-facing presentation.

See the [trust model](docs/trust-model.md), [implementation guide](docs/implementation-guide.md),
and [security policy](SECURITY.md).

## Contributing

Independent validators, carrier mappings, and compatibility results are
first-class contributions. Read [CONTRIBUTING.md](CONTRIBUTING.md), run both test
suites, and use the implementation-report issue template to report an external
implementation.

## License

The reference implementation is available under the [MIT License](LICENSE).
The Internet-Draft has its own copyright and legal notices.
