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
the reference implementations. Exact English diagnostics are a repository
regression contract, not protocol semantics; another implementation can use
different wording while preserving validity and requirement level.

## Schema profiles

The base schemas check normative machine-expressible constraints and allow
extensions. The strict schemas implement the repository's optional closed-field
and size-limit policy. Reports must state which schema or validator mode was
used.

## Carrier association fixture

[`../interoperability/a2a-marc-disclosure-lifecycle.json`](../interoperability/a2a-marc-disclosure-lifecycle.json)
provides one experimental A2A-style lifecycle. It checks that `CLARIFY` and
`RETRIEVE` remain attached to their Messages and that the terminal `ANSWER`
remains attached to the Artifact. It is not a formal A2A extension.

## Testing another implementation

1. Pin the draft revision, schema profile, and repository release.
2. Parse each vector without rewriting values.
3. Validate the appropriate MARC profile.
4. Preserve error/warning classification for normative and recommendation-level
   cases.
5. Test Core-to-Disclosure projection when implemented.
6. For a carrier mapping, verify the target object as well as payload delivery.
7. Report implementation provenance and whether code or validation logic was
   independently developed.
8. Record deviations and unsupported functions explicitly.

## Built-in checks

```bash
python -m pytest tests/test_interoperability.py \
  tests/test_disclosure_interoperability.py \
  tests/test_a2a_lifecycle_profile.py
npm run test:interop
```
