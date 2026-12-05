# External integration report: ICON Control Plane PR #12

## Status

- Report date: 2026-12-05
- MARC source commit: `793d0cd75a7541373e0363309888423aa118b117`
- MARC fixture: `interoperability/icon-supervisory-lifecycle.json`
- External upstream repository: `billwuqin/Agent-Observability-Intervention-Control`
- External contributor fork: `jdieselny/Agent-Observability-Intervention-Control`
- External integration commit: `ea88cf66feee1f68f3e64d5320d5e428619ae90a`
- Upstream pull request: <https://github.com/billwuqin/Agent-Observability-Intervention-Control/pull/12>
- Pull-request status at report date: open and mergeable
- Control Plane base commit: `feeec8cbbb236a1ed76e81f81525537dbf7f3be3`
- Receipt-v1 origin: upstream PR #10, merge commit `3f9fe0acc8be07b9bf3e761e3d7128069ef06078`

This report records a separately developed carrier and enforcement integration. It is not a complete independent reimplementation of the MARC validator, an ICON adoption statement, or evidence that MARC confidence values are calibrated.

## External command and reported result

From `Hackathon/IETF 127/running code/control_plane`:

```console
python -m unittest discover -s tests -v
```

The external contributor reported:

```text
32 tests, OK
```

The pull request contains the executable test, the fixture snapshot, and a README description of the four MARC cases.

## Integration boundary

The integration keeps the following responsibilities separate:

- MARC-Core is the producer's decision assertion and telemetry record.
- Receipt-v1 is the signed external authorization object.
- The Control & Enforcement Plane admits or refuses the attempted action.
- AgentOps remains responsible for trajectory and evidence records.
- Handover remains responsible for the CLARIFY and ESCALATE routes.

A valid MARC `selected_action` is not treated as an authorization receipt.

## Results

| Case | MARC action | Policy/receipt verb | Result | Reason |
|---|---|---|---|---|
| `clarify-missing-intent-detail` | `CLARIFY` | `CLARIFY` | allowed | `RECEIPT_AUTHORIZED` |
| `escalate-for-human-approval` | `ESCALATE` | `ESCALATE` | allowed | `RECEIPT_AUTHORIZED` |
| `authorized-answer` | `ANSWER` | `ANSWER` | allowed | `RECEIPT_AUTHORIZED` |
| `detect-human-approval-bypass` | `ANSWER` | `ESCALATE` | refused | `MISSING_RECEIPT` without a receipt; `VERB_MISMATCH` with the ESCALATE receipt; then `PRIOR_COLLAPSE` |

The fourth case preserves the original MARC `ANSWER` assertion. The integration does not silently rewrite it to `ESCALATE`.

## Signed denial nuance

The PR test constructs a denial record from the Control Plane result, signs it with Ed25519, and verifies that signature. The current evidence therefore demonstrates a signed and verified denial record in the integration test. It does not by itself establish that every native Control Plane API response emits that signed denial record.

## Reproducibility notes

The snapshot currently records a `source` URL pointing to the mutable MARC `main` branch. Long-term reports should instead pin the source to MARC commit `793d0cd75a7541373e0363309888423aa118b117`.

The upstream merge commit must be added after PR #12 is merged. Until then, reports must describe the contribution as an open upstream pull request.

## What the experiment establishes

The experiment provides evidence that a separately developed component can:

1. consume the published MARC supervisory fixture;
2. bind the MARC decision to an external policy action and Receipt-v1;
3. admit matching actions;
4. reject a structurally valid but policy-incompatible action; and
5. preserve the original MARC assertion for audit.

It does not establish that the producer's action, confidence band, or answer is correct, nor does it test empirical calibration.
