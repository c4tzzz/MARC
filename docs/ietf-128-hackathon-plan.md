# IETF 128 Hackathon plan: MARC decision telemetry in ICON

## Project goal

Test whether MARC-Core can be consumed as decision-point telemetry by an ICON
Agent Supervisory Plane, while preserving a strict separation between:

- the agent's MARC assertion;
- external policy and authorization decisions;
- supervisory compliance checks;
- intervention/control mechanisms; and
- the minimized MARC-Disclosure sent to a human or another receiver.

The IETF 128 Hackathon is scheduled for 6–7 March 2027 in Kuala Lumpur and
online. This project is intended as a small interoperability experiment, not a
claim that ICON or A2A has adopted MARC.

## Selected IETF 127 integration points

The main integration point is the **Control & Enforcement Plane**. It owns the
exact-action authorization result and Receipt-v1 processing.

The other IETF 127 components retain their existing roles:

- **AgentOps observability** owns trajectory events, evidence references,
  metrics, and diagnosis outputs. MARC adds one bounded decision assertion; it
  does not replace the event stream.
- **Agent handover** owns the `CLARIFY` and `ESCALATE` routes, including human
  handover and intervention behavior.
- **MARC-Core** remains producer decision telemetry. It is not an authorization
  receipt and must never override the gate.

## Existing external baseline

A separately developed adapter is available in
[Agent-Observability-Intervention-Control PR #12](https://github.com/billwuqin/Agent-Observability-Intervention-Control/pull/12),
commit `ea88cf66feee1f68f3e64d5320d5e428619ae90a`.

The external integration uses Receipt-v1 and reports 32 successful tests. It
admits matching `CLARIFY`, `ESCALATE`, and `ANSWER` actions and refuses a valid
MARC `ANSWER` when the external policy receipt binds `ESCALATE`. The original
MARC assertion is preserved.

See the [integration report](../interoperability/reports/icon-control-plane-pr12.md).
The upstream pull request and merge status must be refreshed before the
Hackathon report is finalized.

## Proposed architecture

```text
Agent / host controller
        |
        | MARC-Core decision assertion
        v
ICON Agent Supervisory Plane
        |\
        | +-- AgentOps trajectory and evidence
        | +-- external policy and current state
        |
        +-- validate MARC version and structure
        +-- retain carrier binding to decision_id
        |
        v
Control & Enforcement Plane
        |
        +-- Receipt-v1: principal, target, verb, payload digest, freshness
        +-- ALLOWED or REFUSED
        |
        +-- Handover route for CLARIFY / ESCALATE
        |
        v
MARC-Disclosure ------------------> Human Oversight / receiver
```

A policy or authorization mismatch is reported separately. The supervisory
plane does not silently rewrite the agent's MARC assertion.

## Scenarios

| Scenario | External policy | MARC assertion | Expected result |
| --- | --- | --- | --- |
| Missing intent detail | `CLARIFY` required | `CLARIFY / ambiguity` | Receipt matches; route clarification. |
| Human approval required | `ESCALATE` required | `ESCALATE / safety / human` | Receipt matches; route to human oversight. |
| Authorized low-impact result | `ANSWER` allowed | `ANSWER / high / answer` | Receipt matches; allow and present disclosure. |
| Approval bypass | `ESCALATE` required | Valid `ANSWER` record | Refuse with missing receipt or verb mismatch; preserve the assertion. |
| Invalid MARC object | Policy would allow `ANSWER` | Invalid `ANSWER` record | Reject before policy or authorization processing. |
| Unsupported MARC version | Policy would allow `ANSWER` | `marc_version: 2.0` | Return unsupported version; do not evaluate policy or disclose. |

The positive lifecycle fixture is
[`../interoperability/icon-supervisory-lifecycle.json`](../interoperability/icon-supervisory-lifecycle.json).
The receiver-negative fixture is
[`../interoperability/icon-supervisory-negative-cases.json`](../interoperability/icon-supervisory-negative-cases.json).
A local executable example is under
[`../integrations/icon-supervisory-plane/`](../integrations/icon-supervisory-plane/).

## Work packages

### WP1 — Requirements and field mapping

- obtain ICON contributor review of the MARC requirement classifications;
- distinguish MARC decision telemetry from trajectory, authorization,
  intervention, and audit data; and
- record gaps without adding unrelated fields to MARC-Core.

### WP2 — Control Plane and Receipt-v1

- use the IETF 127 Control & Enforcement Plane as the main adapter point;
- pin the MARC and Control Plane commits used by the experiment;
- bind the attempted action and MARC payload to Receipt-v1;
- preserve the original MARC assertion on allow and refusal;
- distinguish native gate output from denial records added by test or adapter
  code; and
- record the upstream PR merge commit when available.

### WP3 — AgentOps and Handover

- correlate `decision_id` with AgentOps trajectory/evidence records;
- route `CLARIFY` and `ESCALATE` through the Handover implementation; and
- keep trajectory and intervention semantics outside the MARC 1.0 vocabulary.

### WP4 — Interoperability checks

- validate MARC-Core and MARC-Disclosure with an implementation independent of
  the reference validator where possible;
- verify `decision_id`/carrier association survives every adapter;
- test accepted, rejected, missing, invalid, and unsupported-version records;
- verify that a valid but policy-inconsistent record is detected; and
- verify that no component treats MARC validity as authorization.

### WP5 — Evaluation and report

- run repeated cases with declared confidence bands and observed outcomes;
- use `marc evaluate` to produce protocol-neutral outcome summaries;
- document versions, commands, failures, ambiguities, and unsupported features;
- publish a short interoperability report and any code required to reproduce it.

## Success criteria

1. Every MARC record is version-checked and structurally validated before use.
2. Invalid or unsupported records do not reach policy or authorization as valid
   assertions.
3. External policy and Receipt-v1 authorization remain authoritative.
4. The exact decision association is preserved across the integration.
5. `CLARIFY` and `ESCALATE` produce the intended Handover/human path.
6. A valid MARC record that conflicts with policy is refused rather than
   accepted or silently modified.
7. The test can be reproduced by a second participant from public artifacts.
8. The final report distinguishes successful transport from correct or
   calibrated producer behavior.

## Non-goals

- standardizing agent authorization or credentials;
- exposing chain-of-thought;
- defining pause, kill, rollback, or approval protocol messages;
- replacing AgentOps trajectory records or the ICON control plane;
- claiming that a confidence declaration is correct merely because it is valid;
- changing the MARC 1.0 vocabulary solely to satisfy one prototype.

## Preparation schedule

### December 2026

- preserve and review the external PR #12 result;
- pin the MARC fixture source and record the eventual upstream merge commit;
- complete invalid-record and unsupported-version receiver tests;
- maintain the draft-c4tz-marc-04 working source and ISE response matrix.

### January–February 2027

- obtain ICON review of the requirements mapping;
- connect AgentOps trajectory correlation and Handover routes;
- recruit at least one additional reproducer or independent validator;
- register the project on the IETF 128 Hackathon wiki and announce it on the
  Hackathon list;
- freeze the commits and commands used for the event.

### Saturday, 6 March 2027

- run the baseline IETF 127 components;
- verify the Receipt-v1 / Control Plane adapter;
- connect AgentOps correlation and the Handover path;
- execute the positive and receiver-negative scenarios.

### Sunday, 7 March 2027

- run independent or cross-language checks;
- capture results and outstanding gaps;
- prepare the short results presentation and public report.

## Requested collaboration

Useful contributions include:

- review of the ICON requirement classifications;
- independent reproduction of PR #12;
- an independent MARC validator or adapter in another language;
- an AgentOps event correlation implementation;
- a Handover/UI integration for `CLARIFY` and `ESCALATE`; or
- review of the final interoperability report.
