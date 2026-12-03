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

## Relationship to IETF 127 running code

The experiment is designed to reuse, rather than replace, the IETF 127 ICON
prototypes:

- **AgentOps observability** supplies trajectory events, evidence references,
  metrics, and diagnosis outputs. MARC adds one bounded decision assertion; it
  does not replace the event stream.
- **Control & Enforcement Plane** supplies exact-action authorization and
  refusal. MARC is not an authorization receipt and must never override the
  gate.
- **Agent handover** supplies intervention and handover behavior. MARC can
  represent `ESCALATE` or `CLARIFY`, while the handover implementation performs
  routing, acknowledgement, state transfer, or intervention.

## Proposed architecture

```text
Agent / host controller
        |
        | MARC-Core decision assertion
        v
ICON Agent Supervisory Plane
        |\
        | +-- external policy / authorization / current state
        |
        +-- validate MARC structure
        +-- compare selected action with required policy action
        +-- retain carrier binding to decision_id
        |
        | compliant assertion
        v
MARC-Disclosure ------------------> Human Oversight / receiver

A policy mismatch is reported; the supervisory plane does not silently rewrite
the agent's assertion.
```

## Initial scenarios

| Scenario | External policy | MARC assertion | Expected result |
| --- | --- | --- | --- |
| Missing intent detail | `CLARIFY` required | `CLARIFY / ambiguity` | Accept assertion and send a clarification disclosure. |
| Human approval required | `ESCALATE` required | `ESCALATE / safety / human` | Accept assertion and route a disclosure to human oversight. |
| Authorized low-impact result | `ANSWER` allowed | `ANSWER / high / answer` | Accept assertion and present the final disclosure. |
| Approval bypass | `ESCALATE` required | Valid `ANSWER` record | Detect policy mismatch, preserve the original assertion, and request supervisory intervention. |

The fixture is
[`../interoperability/icon-supervisory-lifecycle.json`](../interoperability/icon-supervisory-lifecycle.json).
A local executable example is under
[`../integrations/icon-supervisory-plane/`](../integrations/icon-supervisory-plane/).

## Work packages

### WP1 — Requirements and field mapping

- review the mapping against ICON Observability, Control, and Intervention
  requirements;
- identify which data is MARC, ICON trajectory telemetry, authorization, or
  intervention state; and
- record gaps without adding unrelated fields to MARC-Core.

### WP2 — Adapter to IETF 127 code

- attach or correlate MARC-Core with an AgentOps decision/event record;
- feed the MARC assertion and external policy context to the supervisory check;
- keep Control Plane authorization receipts authoritative; and
- route `ESCALATE`/`CLARIFY` into the handover path.

### WP3 — Interoperability checks

- validate MARC-Core and MARC-Disclosure with an implementation independent of
  the reference validator where possible;
- verify `decision_id`/carrier association survives the adapter;
- test accepted, rejected, missing, invalid, and unsupported-version records;
- verify that a valid but policy-inconsistent record is detected; and
- verify that the supervisory plane never treats MARC as authorization.

### WP4 — Evaluation and report

- run repeated cases with declared confidence bands and observed outcomes;
- use `marc evaluate` to produce protocol-neutral outcome summaries;
- document versions, commands, failures, ambiguities, and unsupported features;
- publish a short interoperability report and any code required to reproduce it.

## Success criteria

1. Every MARC record is structurally validated before use.
2. External policy and authorization remain authoritative.
3. The exact decision association is preserved across the integration.
4. `CLARIFY` and `ESCALATE` produce the intended supervisory/human path.
5. A valid MARC record that conflicts with policy is flagged rather than
   accepted or silently modified.
6. The test can be reproduced by a second participant from public artifacts.
7. The final report distinguishes successful transport from correct or
   calibrated producer behavior.

## Non-goals

- standardizing agent authorization or credentials;
- exposing chain-of-thought;
- defining pause, kill, rollback, or approval protocol messages;
- replacing AgentOps trajectory records or the ICON control plane;
- claiming that a confidence declaration is correct merely because it is valid;
- changing the MARC 1.0 vocabulary solely to satisfy one prototype.

## Preparation schedule

### Before the Hackathon

- agree with the ICON contributors on the preferred IETF 127 adapter point;
- review the requirements mapping and fixture;
- recruit at least one external tester or second implementation;
- prepare a branch or small adapter against the selected running-code project;
- register the project on the IETF 128 Hackathon wiki and mailing list.

### Saturday, 6 March 2027

- run the baseline IETF 127 code;
- integrate MARC-Core ingestion and policy comparison;
- connect the disclosure/handover path;
- execute the four initial scenarios.

### Sunday, 7 March 2027

- run independent or cross-language checks;
- test failure and unsupported-version cases;
- capture results and outstanding gaps;
- prepare the short results presentation and public report.

## Requested collaboration

Useful contributions include:

- review of the ICON requirement classifications;
- selection of the IETF 127 code path to extend;
- an independent validator or adapter in another language;
- an AgentOps event correlation implementation;
- a Control Plane policy/authorization integration; or
- a handover/UI integration for `CLARIFY` and `ESCALATE`.
