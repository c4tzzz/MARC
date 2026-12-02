# Trust model

MARC is an individual Internet-Draft with intended status Experimental.

> A MARC record is an assertion about a decision point. It is not proof that the
> selected action, confidence band, uncertainty source, confidence target, or
> answer is correct.

## Trust contexts

| Context | Meaning |
| --- | --- |
| `local` | Producer and receiver operate within one administrative domain. |
| `delegated` | A component produces the assertion under the receiver's operational policy. |
| `cross-domain` | The assertion arrives from another administrative domain. |
| `attested` | External mechanisms bind it to an authenticated emitter and context. |

These contexts can overlap. Authentication establishes who sent an assertion;
it does not establish that the assertion is calibrated or correct.

## Delegated context

MARC does not independently decide that a request concerns safety, law, policy,
or a particular task domain. A host controller can rely on context from a
policy engine, classifier, gateway, orchestration layer, or other component.
The resulting MARC record therefore can carry a delegated assertion. A receiver
must decide whether that delegation is acceptable under its own policy.

## Carrier protections

Cross-domain or automation-relevant use needs protections outside MARC for
identity, authenticated integrity, confidentiality where appropriate, replay
handling, request binding, and provenance. Object-level signing can be useful
when a record is stored or forwarded separately from its protected carrier, but
this repository does not define a signature format.

A `recommended_next_step` is not an authorization grant. Receivers must retain
their ordinary authorization, validation, provenance, and safety controls.

Schema validity establishes only shape and mechanically testable relationships.
Calibration and correctness must be evaluated separately.
