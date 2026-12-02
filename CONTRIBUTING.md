# Contributing

Contributions should improve implementability, validation, evaluation, or
independent interoperability for `draft-c4tz-marc-03`. The Internet-Draft is the
specification source; this repository must not silently introduce new MARC
semantics.

We welcome:

- independent validators and language implementations;
- carrier mappings and association tests;
- positive and negative conformance vectors;
- external evaluation datasets and calibration reports;
- documentation clarifications; and
- security or privacy hardening.

## Before opening a pull request

```bash
python -m pip install -e ".[dev]"
npm ci
python -m pytest
npm run build
npm test
python tools/check_repository_consistency.py
```

A change to fields, enumerations, required relationships, or normative behavior
must cite the applicable draft section. If the draft is silent, open a
Specification ambiguity issue rather than encoding a new rule as if it were
normative.

## Validation modes

Do not confuse the optional strict reference profile with protocol conformance.
Base validators and schemas enforce mechanically checkable draft requirements.
Strict mode adds a local closed-field and size-limit policy. New diagnostics
must identify which category they belong to.

## Interoperability reports

An external report should include:

- draft revision and implementation version;
- implementation authorship and development provenance;
- tested profiles and functions;
- schema/validator mode;
- input vectors and observed results;
- carrier version and mapping, where applicable; and
- known deviations or unsupported behavior.

Use the implementation-report issue template when public disclosure is
appropriate. Report security vulnerabilities privately according to
[SECURITY.md](SECURITY.md).
