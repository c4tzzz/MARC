# Independent Stream review response matrix for draft-c4tz-marc-04

This working document tracks the issues raised during the initial Independent Submissions Editor review. It is not part of the normative specification.

| Review issue | Planned draft-c4tz-marc-04 response | Current evidence | Status |
|---|---|---|---|
| Pseudonymous authorship | Publish the next revision under `Anton Maurette`; retain `c4tz` only as a repository handle where useful. | Working `draft/draft-c4tz-marc-04.xml` uses the real author name. | Implemented in working source |
| Repeated introductory material | Replace the existing introduction with a concise problem, contribution, trust boundary, experiment, and stream statement. | Working -04 introduction is reduced to five paragraphs. | Implemented in working source |
| Overlap with A2A and related agent work | Define MARC as a protocol-neutral decision-telemetry profile, not a transport, task protocol, authorization system, or intervention protocol. Document A2A and ICON mappings as experiments rather than adoption claims. | A2A lifecycle fixture; ICON requirements mapping; Control Plane PR #12. | Substantially addressed |
| Not every actor can reliably produce confidence | Separate producer conformance from validator, projector, receiver, and carrier roles. Require a producer to use and document a derivation method. | Repository implementation guide and working -04 role-specific conformance. | Implemented in working source |
| Usefulness of an assertion that is not presumed correct | State that MARC creates a stable assertion for preservation, audit, comparison, external policy checks, and empirical evaluation. It does not certify correctness. | `marc evaluate`; external policy mismatch scenario in PR #12. | Implemented and experimentally supported |
| How the controller obtains context, including safety context | State that MARC does not infer safety, law, policy, or authorization. The host supplies context from a policy engine, classifier, gateway, orchestrator, or other component. | ICON mapping and supervisory-plane example. | Implemented in working source |
| Delegated trust | Make delegated context explicit while keeping the receiver responsible for accepting or rejecting the delegation. Separate MARC validity from policy and authorization. | Receipt-v1 / Control Plane integration refuses a valid MARC action on policy mismatch. | Implemented and externally exercised |
| Secure transport and object signatures | Require authenticated integrity and context binding across trust boundaries or for automation-relevant use. Recommend object-level integrity/provenance when MARC is detached from its protected carrier. Do not invent a MARC-specific signature format. | Receipt-v1 binds principal, target, verb, payload digest, freshness, and signatures in the external integration. | Implemented in working source |
| Formal schema definition | Make the embedded JSON Schemas normative for machine-expressible JSON structure, while prose remains normative for semantics. Align the schemas with the repository's specification-compatible profile. | Base and strict repository schemas; anti-drift CI. | Implemented in working source |
| Receiver behavior | Define invalid-object rejection, unsupported-version handling, absent-MARC semantics, opaque forwarding, and preservation of rejected producer assertions. | New negative receiver fixture and tests. | Implemented in working source |
| Independent implementation experience | Report the separately developed Control & Enforcement Plane integration precisely, including its limitations and open-PR status. | External commit `ea88cf66...`, upstream PR #12, reported 32 tests. | Available; upstream merge pending |

## Remaining before submission

- Run xml2rfc and idnits against the working XML.
- Review every new `MUST`, `MUST NOT`, `SHOULD`, and `MAY` for necessity and consistency.
- Refresh the PR #12 status, upstream merge commit, and fixture source pin.
- Reconcile the embedded schemas with the final repository schemas byte-for-byte where practical.
- Confirm the author email and publication date.
- Obtain Qin's review of the MARC-to-ICON requirement classification.
