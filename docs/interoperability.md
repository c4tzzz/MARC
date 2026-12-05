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

## Supervisory-plane policy fixtures

[`../interoperability/icon-supervisory-lifecycle.json`](../interoperability/icon-supervisory-lifecycle.json)
provides a protocol-neutral ICON-style experiment. It checks a producer's valid
MARC-Core assertion against an external supervisory policy result.

[`../interoperability/icon-supervisory-negative-cases.json`](../interoperability/icon-supervisory-negative-cases.json)
checks receiver behavior before policy use. An invalid MARC object and an
unsupported major version are rejected without policy evaluation or disclosure.

These fixtures distinguish:

1. MARC version and structural validation;
2. external policy comparison;
3. authorization by a separate control plane;
4. carrier-object association;
5. disclosure routing; and
6. later empirical evaluation of producer behavior.

A successful result at one layer does not prove success at another. In
particular, a valid MARC record is never treated as authorization. When policy
requires `ESCALATE` but the producer declares `ANSWER`, the supervisory example
reports a policy mismatch, preserves the original assertion, and does not
silently rewrite or disclose it.

See the [ICON requirements mapping](icon-requirements-mapping.md),
[IETF 128 Hackathon plan](ietf-128-hackathon-plan.md), executable
[`icon-supervisory-plane` example](../integrations/icon-supervisory-plane/README.md),
and [external Control Plane PR #12 report](../interoperability/reports/icon-control-plane-pr12.md).

## Testing another implementation

1. Pin the draft revision, schema profile, repository release, and fixture
   commit.
2. Parse each vector without rewriting its values.
3. Validate the appropriate MARC profile before policy or authorization use.
4. Preserve error/warning classification for normative and recommendation-level
   cases.
5. Test Core-to-Disclosure projection when implemented.
6. For a carrier mapping, verify the target object as well as payload delivery.
7. For a supervisory integration, keep validation, authorization, policy
   comparison, intervention, and disclosure as distinguishable results.
8. Preserve a rejected producer assertion and record the external decision
   separately.
9. Report implementation provenance and whether code or validation logic was
   independently developed.
10. Record deviations and unsupported functions explicitly.

## Built-in checks

```bash
python -m pytest tests/test_interoperability.py \
  tests/test_disclosure_interoperability.py \
  tests/test_a2a_lifecycle_profile.py \
  tests/test_icon_supervisory_fixture.py \
  tests/test_draft04_xml.py
npm run test:interop
```
