# Receiver processing

This document gives deterministic reference behavior for consuming MARC 1.0.
It does not define transport-specific error messages or task-state transitions.

## No MARC object

Absence of MARC metadata means that no MARC assertion was supplied. It does not
mean high confidence, low confidence, no uncertainty, or successful validation.

## Supported version

The reference validators interpret only `marc_version: "1.0"`. An unsupported
version is invalid for semantic interpretation by this implementation. A
carrier can preserve and forward the original object opaquely when its own rules
allow that, but it must not relabel or silently reinterpret the object as MARC
1.0.

## Invalid records

A receiver must not use a structurally invalid MARC object for routing,
authorization, escalation, or user-facing confidence presentation. It can retain
the raw object for diagnostics subject to privacy and retention policy.

Unknown enumerated values are invalid for MARC 1.0 interpretation. A receiver
must not map them silently to a known value.

## Extensions

The default validators accept private extension fields. An unrecognized field
without the recommended `x_` prefix produces a warning. A deployment that needs
a closed schema can select the strict reference profile, which rejects such
fields and applies local size limits.

A receiver that ignores an extension must preserve the semantics of every
recognized required field. It must not infer that an ignored extension changes a
required field's meaning.

## Local policy

A locally rejected but structurally valid object is not automatically a MARC
conformance failure. Reports should distinguish:

- invalid MARC structure or cross-field semantics;
- an unsupported MARC version;
- an extension or strict-profile policy failure; and
- rejection by local trust, authorization, safety, or business policy.

## Security boundary

Authentication identifies an emitter; it does not prove that the assertion is
correct or calibrated. Metadata that crosses a trust boundary or controls
routing, automation, escalation, or presentation needs authenticated integrity,
request or object binding, replay handling, and confidentiality where the
metadata is sensitive. Those mechanisms belong to the carrier or deployment.
