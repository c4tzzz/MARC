# Implementation guide

This guide explains how to consume the reference artifacts for
`draft-c4tz-marc-03`. The Internet-Draft remains the source of MARC semantics.

## Prerequisite: a host controller

MARC does not derive capability, uncertainty, safety, or confidence values. A
producer needs a documented host method that supplies the context and the
assertion. That method can involve a model, gateway, policy engine, evaluator,
or orchestrator, but it is outside this repository.

A component that only validates, projects, displays, or transports MARC does
not need to calculate those values.

## Emit MARC-Core

At a MARC decision point:

1. set `marc_version` to `1.0`;
2. estimate `pre_capability` before final-answer commitment;
3. include all five numeric uncertainty classes in `[0.0, 1.0]`;
4. choose one canonical `primary_source` and optional `secondary_source`;
5. choose the best available `remediability` and one `selected_action`;
6. assign `confidence_band` and its `confidence_target`;
7. include a concise `recommended_next_step`; and
8. for `ANSWER`, include non-null `post_answer_confidence` and set
   `confidence_target` to `answer`.

The five uncertainty scores are salience or severity estimates, not mutually
exclusive probabilities, and need not sum to one.

The `safety` class is a control constraint for operational convenience. MARC
does not determine that a request is safety-related. The host environment must
supply the relevant policy or classification context.

## Validate

Python:

```python
from marc import validate_core, validate_disclosure
```

TypeScript:

```typescript
import { validateCore, validateDisclosure } from "./typescript/dist/index.js";
```

Hard errors cover required fields, types, bounds, enums, strict extension names,
and mechanically checkable cross-field rules. Supported action/remediability
`SHOULD` relationships are returned as warnings.

For both MARC-Core and MARC-Disclosure, an exposed `selected_action: "ANSWER"`
requires `confidence_target: "answer"`.

## Project MARC-Disclosure

Call `project_disclosure(core, content)` or `projectDisclosure(core, content)`
after the selected action has user-visible content. The projection preserves:

- user-visible content;
- `confidence_band` and `confidence_target`;
- `primary_source` as `uncertainty_source`;
- `recommended_next_step`; and
- optionally `selected_action`.

It omits numeric capability, uncertainty, and answer-confidence values by
default.

For a non-terminal `RETRIEVE`, `TOOL`, or `DELIBERATE` decision, a deployment
can defer user-facing disclosure until reassessment, while a carrier can still
attach a disclosure to a status message when that mapping is documented.

## Carry and receive

A carrier mapping must preserve both field meaning and association with the
intended decision, message, answer, or artifact. Delivery of the bytes alone is
not sufficient.

MARC does not supply authentication, authorization, integrity,
confidentiality, replay protection, request binding, or provenance. Apply the
carrier and local-policy protections appropriate to the trust boundary.

## What structural validation cannot prove

Validation does not establish that:

- a score was calculated at the correct time;
- a source attribution or action is correct;
- a confidence band is calibrated;
- a policy ran before action selection;
- a control loop terminates; or
- a receiver should trust or execute the recommendation.

Those properties require operational evidence and evaluation.
