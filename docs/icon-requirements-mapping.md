# MARC mapping to ICON requirements

This note maps MARC 1.0, as implemented for
[`draft-c4tz-marc-03`](https://datatracker.ietf.org/doc/draft-c4tz-marc/03/),
to the requirements in
[`draft-mcw-opsawg-icon-requirements-04`](https://datatracker.ietf.org/doc/draft-mcw-opsawg-icon-requirements/04/)
and the architecture described by
[`draft-wnd-opsawg-icon-ps-02`](https://datatracker.ietf.org/doc/draft-wnd-opsawg-icon-ps/02/).

This is an experimental implementation mapping. It does not claim ICON adoption,
complete ICON conformance, or that MARC replaces an authorization, policy,
telemetry, audit, or intervention protocol.

## Architectural placement

The narrow MARC role is:

```text
Agent Enforcement Plane
  host controller assertion
          |
          v
      MARC-Core ----------------------+
          |                           |
          | decision telemetry        | external authorization,
          v                           | policy, state and evidence
Agent Supervisory Plane <-------------+
          |
          | policy check / evaluation / routing
          v
MARC-Disclosure + carrier binding
          |
          v
Human Oversight or another receiver
```

`MARC-Core` is suitable as one machine-readable decision-point telemetry
record. The supervisory plane must evaluate it with external policy,
authorization, operational state, provenance, and evidence. A valid MARC record
is not an authorization receipt and is not proof that the producer's assertion
is correct.

`MARC-Disclosure` is a minimized, optional projection for a human-facing or
machine-facing receiver. It is not limited to user interfaces. The carrying
protocol must preserve the association between the disclosure and the exact
decision, message, result, or artifact to which it applies.

## Coverage labels

- **Direct contribution**: MARC directly represents part of the requirement.
- **Partial contribution**: MARC supplies a useful signal, but other ICON
  components are required to satisfy the requirement.
- **Out of scope**: MARC intentionally does not implement the requirement.

## Observability requirements

| Requirement | Coverage | MARC contribution | Remaining ICON function |
| --- | --- | --- | --- |
| OBS-1 Step-by-Step CoT and Execution Trajectory Capture | Partial contribution | `decision_id`, `parent_decision_id`, `iteration`, and `selected_action` can mark observable decision points. | MARC does not expose chain-of-thought, plans, complete execution steps, configuration diffs, or network observations. A trajectory/event model remains necessary. |
| OBS-2 Reasoning and Knowledge Provenance | Partial contribution | `pre_capability`, `post_answer_confidence`, `confidence_band`, `confidence_target`, uncertainty attribution, and `calibration_profile` provide bounded decision metadata without requiring internal reasoning disclosure. | MARC does not carry evidence chains, retrieved-source versions, matching weights, intent interpretation, or full provenance. These must be correlated by the carrier or observability system. |
| OBS-3 Tool Invocation Capture | Out of scope | `selected_action: TOOL` can state that tool use was selected. | Tool identity, input, output, parameters, execution result, and selection rationale require a separate tool-event record. |
| OBS-4 Human-on-the-Loop and Multi-Agent Delegation | Partial contribution | `CLARIFY`, `ESCALATE`, `remediability: human`, `recommended_next_step`, and decision correlation identify requests for clarification or supervision. | Complete human intervention events, agent-to-agent messages, task delegation paths, and collaboration state require a carrier/trajectory model. |
| OBS-5 Telemetry Integrity and Completeness Protection | Out of scope | MARC defines fields that can be integrity-protected as one object. | Hashing, signatures, completeness proofs, replay protection, authenticated transport, and omission detection are carrier/deployment responsibilities. |
| OBS-6 Privacy Protection | Partial contribution | MARC-Disclosure minimizes data by omitting numeric internal scores by default. | Context-aware redaction of prompts, topology, PII, credentials, and free text is not defined by MARC. |
| OBS-7 Accountability | Partial contribution | Stable action, uncertainty, target, recommendation, and decision identifiers can be stored in an audit record. | Immutable storage, actor identity, reverse tracing, tool attribution, and binding to network outcomes are outside MARC. |
| OBS-8 Authoritative Clock Synchronization and Event Ordering | Out of scope | None. | Clock synchronization, causal ordering, and distributed timestamps require an observability protocol. |
| OBS-9 Telemetry Pipeline Resilience | Out of scope | None. | Backpressure, sampling, retention, collector health, loss detection, and delivery guarantees require telemetry infrastructure. |
| OBS-10 Operational Health, Resource, and Efficiency Metrics | Out of scope | The optional MARC evaluator reports empirical outcome rates by declared band, which is evaluation data rather than operational health telemetry. | Latency, failure rates, token use, TTFT/TPOT, MTTR, rollback rates, and task-completion metrics require a metrics system. |

## Control requirements

| Requirement | Coverage | MARC contribution | Remaining ICON function |
| --- | --- | --- | --- |
| CTL-1 Action Risk Classification | Partial contribution | `safety`, uncertainty attribution, confidence target, and selected action can be inputs to a risk policy. | MARC has no risk-level field and does not calculate impact from operation type, target, or blast radius. |
| CTL-2 Maximum Blast Radius Limits | Out of scope | None. | Scope estimation, thresholds, override, and enforcement require policy and network context. |
| CTL-3 Rate Limiting and Concurrency Control | Out of scope | None. | Queues, rate limits, concurrency counters, rejection feedback, and enforcement are not MARC functions. |
| CTL-4 Action Cancellation Semantics | Out of scope | MARC can describe a later decision, but it does not define cancel, pause, completion, rollback, or acknowledgement commands. | A control/intervention protocol must define action state and cancellation effects. |
| CTL-5 Temporal and Contextual Validity | Partial contribution | `missing_evidence`, `RETRIEVE`, `CLARIFY`, and `recommended_next_step` can disclose that the producer judged context insufficient. | Maintenance windows, timestamps, freshness, data integrity, and authoritative state validation remain external. |
| CTL-6 Separation of Duties | Out of scope | None. | Roles, credentials, permission separation, and enforcement require IAM/authorization components. |
| CTL-7 Fine-Grained Access and Permissions | Out of scope | None. | Domain, device, protocol, tool, datastore, YANG-node, and RPC permissions require authorization systems. |
| CTL-8 Authorization and Approval Escalation | Direct metadata contribution, partial requirement | `ESCALATE`, `remediability: human`, and `recommended_next_step` represent the producer's decision to seek approval or supervision. | MARC does not grant authorization, select approvers, enforce approval chains, or prove approval. |
| CTL-9 Progressive Authorization Upgrade and Downgrade | Out of scope | None. | Authorization-level lifecycle and downgrade enforcement require the supervisory/control plane. |
| CTL-10 Change Attribution and Distributed Locking | Out of scope | `decision_id` can be correlated with an external change record. | Owner identity, resource scope, lock acquisition, expiry, conflict handling, and attribution are external. |
| CTL-11 Cross-Domain Policy Conflict Resolution | Partial contribution | `evidence_conflict`, `safety`, `ABSTAIN`, and `ESCALATE` can disclose a conflict and the chosen response. | MARC does not model policy domains, priorities, deterministic conflict resolution, or override authority. |
| CTL-12 Deterministic Authority Precedence | Out of scope | None. | Authority hierarchy, preemption, and preemption notifications require a control protocol. |
| CTL-13 Intent Validation and Alignment | Partial contribution | `ambiguity` plus `CLARIFY` can expose that the producer cannot safely act on the current intent. | Intent syntax/semantic validation and configuration alignment are external. |
| CTL-14 Degraded Behavior on Control Plane Unreachability | Out of scope | None. | Connectivity detection, fail-safe/fail-hold/fail-local modes, and cached authorization are deployment behavior. |
| CTL-15 Management Plane High Availability and Geographic Isolation | Out of scope | None. | Replication, failover, recovery, and duplicate-execution prevention are infrastructure concerns. |
| CTL-16 Intended vs. Actual State Reconciliation | Out of scope | A later `RETRIEVE`, `TOOL`, `ABSTAIN`, or `ESCALATE` assertion can report a controller response after drift is detected. | Drift detection, desired/actual-state comparison, idempotent remediation, and execution are not MARC functions. |
| CTL-17 Dynamic Boundary Adaptation | Out of scope | MARC can report a decision resulting from a changed boundary, but does not change the boundary. | Policy injection, permission changes, threat inputs, and enforcement remain external. |

## Intervention requirements

| Requirement | Coverage | MARC contribution | Remaining ICON function |
| --- | --- | --- | --- |
| INT-1 Execution Interruption | Out of scope | None. MARC actions are decision outcomes, not out-of-band pause, stop, isolate, or kill commands. | Intervention command semantics, acknowledgement, effect reporting, timeouts, retries, and target state are required elsewhere. |
| INT-2 Rollback and Recovery | Out of scope | `recommended_next_step` may contain human-readable advice, but does not define rollback semantics. | Workflow/task/context rollback, inverse operations, state restoration, and execution reporting require an intervention protocol. |
| INT-3 Escalation | Direct metadata contribution, partial requirement | `ESCALATE`, `remediability: human`, uncertainty attribution, `decision_id`, and `recommended_next_step` provide a stable escalation assertion. | The carrier must preserve runtime context, evidence, actor identity, full provenance, routing, acknowledgement, and handover state. |
| INT-4 Correction | Partial contribution | `CLARIFY`, `RETRIEVE`, `TOOL`, and `DELIBERATE` distinguish several correction paths, while `recommended_next_step` communicates the proposed next step. | Refined-intent injection, operational constraints, context updates, and modification of pending actions require control messages and execution semantics. |

## Candidate ICON data-model refinements surfaced by MARC

The following are discussion candidates, not claims that the ICON requirements
are incomplete:

1. **Decision-point assertion semantics** — a stable way to identify the action
   selected at one decision point, independently of the agent's internal
   implementation.
2. **Confidence target** — every confidence label should identify whether it
   refers to a produced answer, the suitability of answering directly, or the
   suitability of another action.
3. **Pre/post distinction** — pre-decision capability and post-answer confidence
   should not be treated as the same signal.
4. **Uncertainty attribution and remediability** — a supervisory plane benefits
   from knowing both the dominant issue and the class of remediation proposed.
5. **Association binding** — telemetry must remain attached to the exact
   decision, message, result, or artifact to which it applies.
6. **Calibration context** — a declared `low`, `medium`, or `high` band should be
   evaluated in a documented context rather than assumed to have a universal
   numerical meaning.
7. **Selective disclosure** — human-facing or cross-domain receivers may need a
   minimized projection rather than the complete internal telemetry record.
8. **Receiver behavior** — invalid, unsupported-version, absent, or unknown
   metadata should have explicit handling rules and must not silently authorize
   an action.

## Conclusion

MARC can contribute a compact decision-telemetry record at the boundary between
the Agent Enforcement Plane and the Agent Supervisory Plane. It is strongest for
observable action selection, uncertainty attribution, escalation, clarification,
and minimized disclosure. It intentionally does not provide complete trajectory
capture, authorization, enforcement, intervention commands, immutable audit,
or telemetry transport.
