# Experimental MARC-over-A2A lifecycle

This document defines one **interop fixture**, not a formal A2A extension and
not an A2A project endorsement. It shows where MARC-Disclosure belongs during a
small task lifecycle so an independent integration can test object association,
not only byte delivery.

## Scope

The fixture carries MARC-Disclosure only. MARC-Core, numeric capability,
uncertainty, and answer-confidence values remain local to the producing agent.

The mapping for this scenario is:

| Lifecycle object | MARC association |
| --- | --- |
| Task | no MARC metadata |
| clarification Message | `CLARIFY / ambiguity` |
| retrieval Message | `RETRIEVE / missing_evidence` |
| final Artifact | `ANSWER / high / answer` |

A Task can contain several decision points, so attaching each disclosure to the
Message or Artifact it describes avoids collapsing distinct decisions into one
task-level value.

## Test assertions

An implementation using
[`a2a-marc-disclosure-lifecycle.json`](../interoperability/a2a-marc-disclosure-lifecycle.json)
passes this fixture when it:

1. leaves the Task without MARC metadata;
2. preserves the clarification disclosure on the clarification Message;
3. preserves the retrieval disclosure on the retrieval Message;
4. preserves the final answer disclosure on the final Artifact; and
5. does not move, merge, or silently reinterpret those disclosures.

The carrier is still responsible for identity, authentication, authorization,
confidentiality, integrity, replay handling, ordering, and task execution.
