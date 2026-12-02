# Mapping guide

This guide maps `draft-c4tz-marc-03` semantics to the reference artifacts. It
does not add MARC requirements.

## MARC-Core fields

| Field | JSON form | Specification-compatible checks |
| --- | --- | --- |
| `marc_version` | string | required, exactly `1.0` |
| `pre_capability` | number | required, `[0.0, 1.0]` |
| `uncertainty` | object | all five canonical scores required and bounded |
| `primary_source` | enum | required; `none` rejected |
| `remediability` | enum | required |
| `selected_action` | enum | required, case-sensitive |
| `confidence_band` | enum | required: `low`, `medium`, or `high` |
| `confidence_target` | enum | required |
| `recommended_next_step` | string | required and non-empty |
| identifiers and loop fields | string/integer | optional; basic type/range checks |
| `secondary_source` | enum or null | optional |
| `post_answer_confidence` | number or null | non-null for `ANSWER`; bounded when numeric |

## MARC-Disclosure fields

| Field | JSON form | Specification-compatible checks |
| --- | --- | --- |
| `answer` | string | required and non-empty |
| `confidence_band` | enum | required |
| `confidence_target` | enum | required |
| `uncertainty_source` | enum | required |
| `recommended_next_step` | string | required and non-empty |
| `selected_action` | enum | optional |

## Cross-field checks

| Profile and condition | Result |
| --- | --- |
| Core `ANSWER` without non-null `post_answer_confidence` | error |
| Core `ANSWER` with target other than `answer` | error |
| Disclosure exposing `ANSWER` with target other than `answer` | error |
| Core action/remediability recommendation mismatch | warning |
| Repeated primary and secondary source | reference warning |
| Self-parent decision identifier | reference warning |
| `iteration` greater than `max_iterations` | reference warning |

Reference warnings identify suspicious data but do not invent new draft-03
invalidity rules.

## Extensions and strict mode

Default validation accepts private fields. A non-`x_` unrecognized field yields
a warning because the prefix is recommended rather than mandatory in draft-03.
Strict mode rejects it and applies the local limits documented in
[`../schemas/README.md`](../schemas/README.md).

## Projection

| MARC-Disclosure | MARC-Core source |
| --- | --- |
| `answer` | user-visible content associated with the selected action |
| `confidence_band` | `confidence_band` |
| `confidence_target` | `confidence_target` |
| `uncertainty_source` | `primary_source` |
| `recommended_next_step` | `recommended_next_step` |
| `selected_action` | `selected_action`, when exposed |

Numeric `pre_capability`, uncertainty scores, and `post_answer_confidence` are
excluded from the default projection.

## Semantics not mechanically provable

Schemas and validators cannot prove estimate timing or quality, action
correctness, policy ordering, calibration, loop termination, authenticity,
provenance, or human-factors effects. Those require deployment evidence.
