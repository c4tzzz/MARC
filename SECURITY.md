# Security policy

## Security model

MARC metadata can influence routing, tool use, abstention, escalation, audit,
downstream automation, and user reliance. Treat MARC-Core and MARC-Disclosure
as security-relevant assertions.

Implementations must separate untrusted user or retrieved content from control
metadata. Such content must not overwrite `selected_action`, confidence
rendering, or other MARC fields without passing the controller and validation
boundary.

JSON Schemas establish structure only. They do not provide authenticity,
integrity, replay protection, request binding, emitter identity, authorization,
provenance, or calibration.

When MARC metadata crosses a trust boundary or controls routing, automation,
escalation, or user-facing presentation, the carrier or deployment should
provide:

- authenticated integrity;
- binding to the relevant request, message, result, or artifact;
- replay handling;
- emitter identity and provenance appropriate to the decision; and
- confidentiality when the assertion reveals sensitive task or policy state.

An authenticated emitter is not necessarily a correct or calibrated emitter.
A `recommended_next_step` is not an authorization grant. Receivers must retain
their ordinary authorization, validation, provenance, and safety controls.

Object-level signing can be useful when a MARC object is stored, exported, or
forwarded separately from its protected carrier. This repository deliberately
does not define a MARC-specific signature format.

Operational deployments should also:

- constrain tool and retrieval permissions;
- enforce bounds on `RETRIEVE`, `TOOL`, and `DELIBERATE` loops;
- minimize retention of sensitive decision metadata;
- validate before routing or presentation; and
- distinguish structural validity from trust and calibration.

## Reporting a vulnerability

Report vulnerabilities privately through GitHub private vulnerability
reporting: open the repository's **Security** tab and choose **Report a
vulnerability** when available.

Do not include exploit details, affected user data, credentials, or other
sensitive evidence in a public issue. If private reporting is unavailable, open
only a non-sensitive issue requesting a private channel.

Reports should include the affected release or commit, component, impact,
minimal reproduction conditions, and a suggested mitigation when available.
