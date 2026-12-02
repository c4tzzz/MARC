# MARC interoperability artifacts

The artifacts in this directory are aligned with `draft-c4tz-marc-03`.

## MARC-Core vectors

- [`vectors.json`](vectors.json) contains the language-neutral inputs and
  declared outcomes.
- [`expected-results.json`](expected-results.json) contains the canonical compact
  result set.

## MARC-Disclosure vectors

- [`disclosure-vectors.json`](disclosure-vectors.json) contains valid and invalid
  disclosure cases, including the `ANSWER` confidence-target rule.
- [`disclosure-expected-results.json`](disclosure-expected-results.json) contains
  the canonical compact results.

## Carrier fixture

[`a2a-marc-disclosure-lifecycle.json`](a2a-marc-disclosure-lifecycle.json) tests
association across an A2A-style lifecycle. It is experimental and is not a
formal A2A extension specification.

## Run

```bash
python -m pytest tests/test_interoperability.py \
  tests/test_disclosure_interoperability.py \
  tests/test_a2a_lifecycle_profile.py
npm run test:interop
```

Exact message text is a repository regression contract. MARC itself standardizes
semantics and requirement levels, not validator wording.
