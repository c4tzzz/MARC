# Canonical repository vocabulary

`marc-1.0.json` is the repository's machine-readable vocabulary manifest for
MARC 1.0 as implemented for `draft-c4tz-marc-03`.

It records enumerations, required-field lists, action/remediability
recommendations, implementation version, and optional strict-profile limits.
The Internet-Draft remains normative. The manifest exists to prevent accidental
drift between Python, TypeScript, schemas, tests, and package metadata.

Run:

```bash
python tools/check_repository_consistency.py
```
