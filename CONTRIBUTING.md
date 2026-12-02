# Contributing

Contributions should improve implementability, validation, or independent
interoperability for `draft-c4tz-marc-03`. This repository does not replace the
Internet-Draft and must not silently introduce new MARC semantics.

We welcome:

- independent validators and implementation reports;
- carrier mappings and association tests;
- gateway, agent-runtime, and evaluation integrations;
- interoperability results;
- reproducible specification feedback.

Keep integrations small and explicit about their boundary. In particular, do
not present synthetic example scores as a MARC confidence-estimation method.
MARC defines the representation; the host method that derives an assertion is a
separate concern.

Classify supported normative `MUST` violations as errors and supported `SHOULD`
deviations as warnings. If the draft is ambiguous, report the ambiguity instead
of inventing a new normative rule in code.

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
npm ci
python -m pytest
npm run build
npm test
```

Before opening a pull request:

1. update the common vectors for validation behavior changes;
2. keep Python, TypeScript, and JSON Schema behavior aligned where applicable;
3. validate positive and negative examples;
4. update public documentation and fixture versions;
5. state which draft revision is implemented; and
6. avoid claims of IETF, A2A, or other project endorsement.

## Independent implementations

Use the **Implementation report** issue template and include:

- implementation language or framework;
- supported MARC profile and draft revision;
- vector and carrier-association results;
- independently developed versus shared validation logic; and
- deviations or ambiguities discovered.

A failing vector can still provide useful specification evidence.

## Security reports

Do not disclose suspected vulnerabilities in a public issue. Follow
[SECURITY.md](SECURITY.md).
