# Interoperability

MARC interoperability means preserving field semantics and object association
even when implementations use different controller, scoring, storage, or
transport internals.

## Validation contracts

The repository provides two language-neutral vector sets:

- [`../interoperability/vectors.json`](../interoperability/vectors.json) for
  MARC-Core; and
- [`../interoperability/disclosure-vectors.json`](../interoperability/disclosure-vectors.json)
  for MARC-Disclosure.

Each vector declares the record, validity, errors, and warnings expected from
the reference implementations. Exact English messages are a repository
regression contract, not protocol semantics; an independent implementation can
use different wording while preserving validity and requirement level.

## Carrier association fixture

[`../interoperability/a2a-marc-disclosure-lifecycle.json`](../interoperability/a2a-marc-disclosure-lifecycle.json)
provides one experimental A2A-style lifecycle. It checks that `CLARIFY` and
`RETRIEVE` remain attached to their Messages and that the terminal `ANSWER`
remains attached to the Artifact. It is not a formal A2A extension.

## Testing another implementation

1. Parse each vector without rewriting its values.
2. Validate the appropriate MARC profile.
3. Preserve error and warning classification.
4. Test Core-to-Disclosure projection when implemented.
5. For a carrier mapping, verify the target object as well as payload delivery.
6. Report the draft revision, implementation version, tested functions, and
   deviations.

## Built-in checks

```bash
python -m pytest tests/test_interoperability.py \
  tests/test_disclosure_interoperability.py \
  tests/test_a2a_lifecycle_profile.py
npm run test:interop
```
