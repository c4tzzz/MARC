# Implementation guide

This guide explains how to consume the reference artifacts for
`draft-c4tz-marc-03`. The Internet-Draft remains the source of MARC semantics.

## Prerequisite: a host controller

MARC does not derive capability, uncertainty, safety, or confidence values. A
producer needs a documented host method that supplies the context and the
assertion. That method can involve a model, gateway, policy engine, evaluator,
or orchestrator, but it is outside this repository.

A component that only validates, projects, displays, evaluates, or transports
MARC does not need to calculate those values.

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

The uncertainty scores are salience or severity estimates, not mutually
exclusive probabilities, and need not sum to one.

The `safety` class is a control constraint for operational convenience. MARC
does not determine that a request is safety-related. The host environment must
supply the relevant policy or classification context.

## Validate

Python:

```python
from marc import validate_core, validate_disclosure

result = validate_core(record)
strict_result = validate_core(record, strict=True)
```

TypeScript:

```typescript
import { validateCore, validateDisclosure } from "./typescript/dist/index.js";

const result = validateCore(record);
const strictResult = validateCore(record, { strict: true });
```

Default validation enforces mechanically checkable normative constraints.
Unknown private extensions are accepted; missing the recommended `x_` prefix is
a warning. Strict mode turns that local policy and the reference size limits
into errors.

For both MARC-Core and MARC-Disclosure, an exposed
`selected_action: "ANSWER"` requires `confidence_target: "answer"`.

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
intended decision, message, answer, or artifact. Delivery of bytes alone is not
sufficient. Follow [receiver processing](receiver-processing.md) for missing,
invalid, unsupported-version, extension, and local-policy cases.

MARC does not supply authentication, authorization, integrity,
confidentiality, replay protection, request binding, or provenance. Apply the
carrier and local-policy protections appropriate to the trust boundary.

## Evaluate declared confidence

Use `marc evaluate` with an external observation dataset when comparing
confidence bands with observed outcomes. See [evaluation.md](evaluation.md).
The evaluator reports sample behavior; it does not certify calibration.

## What structural validation cannot prove

Validation does not establish that:

- a score was calculated at the correct time;
- a source attribution or action is correct;
- a confidence band is calibrated;
- a policy ran before action selection;
- a control loop terminates; or
- a receiver should trust or execute the recommendation.

Those properties require operational evidence and evaluation.
