# JSON Schema validation aids

These JSON Schema 2020-12 files are non-normative validation aids aligned with
`draft-c4tz-marc-03`.

## Specification-compatible schemas

- `marc-core.schema.json`
- `marc-disclosure.schema.json`

These schemas enforce mechanically expressible `MUST`/`MUST NOT` constraints.
They deliberately allow additional extension fields because MARC permits
private extensions and only recommends the `x_` prefix. The Python and
TypeScript validators report a warning when an unrecognized extension does not
use that prefix.

## Strict reference-profile schemas

- `strict/marc-core.strict.schema.json`
- `strict/marc-disclosure.strict.schema.json`

The strict schemas implement the repository's optional local policy:

- unrecognized fields must use the `x_` prefix;
- reference-profile identifier limits are enforced; and
- `recommended_next_step` is limited to 280 characters.

Those restrictions are not additional MARC protocol requirements. They are
provided for deployments that want deterministic local limits.

The Internet-Draft remains authoritative. No schema can establish calibration,
correct action selection, policy compliance, authenticity, provenance, loop
termination, or operational safety.

For reproducible external tests, pin a release tag or commit rather than using a
moving branch URL.
