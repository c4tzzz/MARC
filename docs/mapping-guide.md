# Mapping guide

This guide maps `draft-c4tz-marc-03` semantics to the reference artifacts. It
does not add MARC requirements.

## MARC-Core fields

| Field | JSON form | Mechanical checks |
| --- | --- | --- |
| `marc_version` | string | required, exactly `1.0` |
| `pre_capability` | number | required, `[0.0, 1.0]` |
| `uncertainty` | object | all five scores required and individually bounded |
| `primary_source` | enum | required; `none` rejected |
| `remediability` | enum | required |
| `selected_action` | enum | required, case-sensitive |
| `confidence_band` | enum | required: `low`, `medium`, or `high` |
| `confidence_target` | enum | required |
| `recommended_next_step` | string | required, 1–280 characters in the reference profile |
| identifiers and loop fields | string/integer | optional; reference-profile limits apply |
| `secondary_source` | enum or null | optional |
| `post_answer_confidence` | number or null | non-null for `ANSWER`; bounded when numeric |

## MARC-Disclosure fields

| Field | JSON form | Mechanical checks |
| --- | --- | --- |
| `answer` | string | required and non-empty |
| `confidence_band` | enum | required |
| `confidence_target` | enum | required |
| `uncertainty_source` | enum | required |
| `recommended_next_step` | string | required, 1–280 characters in the reference profile |
| `selected_action` | enum | optional |

## Cross-field checks

| Profile and condition | Result |
| --- | --- |
| Core `ANSWER` without non-null `post_answer_confidence` | error |
| Core `ANSWER` with target other than `answer` | error |
| Disclosure exposing `ANSWER` with target other than `answer` | error |
| Core action/remediability recommendation mismatch | warning |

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

Schemas and validators cannot prove the timing or quality of estimates, action
correctness, policy ordering, calibration, loop termination, authenticity,
provenance, or human-factors effects. Those require deployment evidence outside
MARC.
