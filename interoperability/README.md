# MARC interoperability artifacts

The artifacts in this directory are aligned with `draft-c4tz-marc-03`.

## MARC-Core vectors

- [`vectors.json`](vectors.json) contains language-neutral inputs and declared
  outcomes.
- [`expected-results.json`](expected-results.json) contains canonical results.

## MARC-Disclosure vectors

- [`disclosure-vectors.json`](disclosure-vectors.json) contains valid and
  invalid disclosure cases, the `ANSWER` confidence-target rule, and extension
  warning behavior.
- [`disclosure-expected-results.json`](disclosure-expected-results.json) contains
  canonical results.

The vectors exercise the specification-compatible validator mode. A report
using the strict reference profile must state that separately.

## Carrier fixture

[`a2a-marc-disclosure-lifecycle.json`](a2a-marc-disclosure-lifecycle.json) tests
association across an A2A-style lifecycle. It is experimental and is not a
formal A2A extension specification.

## External outcomes

Protocol-neutral confidence/outcome observations live under
[`../evaluation/`](../evaluation/). They evaluate declared bands separately
from metadata delivery and object association.

## Run

```bash
python -m pytest tests/test_interoperability.py \
  tests/test_disclosure_interoperability.py \
  tests/test_a2a_lifecycle_profile.py
npm run test:interop
```

Exact message text is a repository regression contract. MARC itself specifies
semantics and requirement levels, not validator wording.
