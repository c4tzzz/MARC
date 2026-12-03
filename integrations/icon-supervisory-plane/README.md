# ICON supervisory-plane integration example

This example demonstrates one narrow integration boundary:

1. an agent or host controller emits a MARC-Core assertion;
2. an ICON-style supervisory component validates the record;
3. the component compares the declared action with an external policy result;
4. a compliant assertion may be projected to MARC-Disclosure; and
5. a policy mismatch is reported without silently rewriting the assertion.

MARC is not used as authorization. The fixture's `policy_context` represents an
external policy or authorization component.

Run from the repository root:

```bash
python integrations/icon-supervisory-plane/example.py
```

The example consumes
[`../../interoperability/icon-supervisory-lifecycle.json`](../../interoperability/icon-supervisory-lifecycle.json).
It performs no network operation and issues no intervention command.
