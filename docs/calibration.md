# Calibration context

A MARC confidence band is useful only when its target and calibration context
are understood. The vocabulary alone does not make `high` comparable across
producers or deployments.

## Calibration profile identifier

`MARC-Core.calibration_profile` is an opaque identifier for the regime used to
map an estimate to `low`, `medium`, or `high`. A deployment using the field
should make the identifier stable and versioned and should document at least:

- the producer/model/controller version;
- the applicable task family and deployment context;
- the confidence target;
- the band thresholds and boundary conventions;
- the evaluation dataset and labeling method; and
- the date or version of the supporting evidence.

Consumers must not treat the identifier as an instruction to fetch or execute a
remote resource automatically.

## MARC-Disclosure

MARC-Disclosure 1.0 does not define a canonical `calibration_profile` field. A
carrier mapping can preserve the association externally, or a deployment can
use a documented private field such as `x_calibration_profile`. Such an
extension does not change the meaning of the required disclosure fields.

When the applicable profile is unknown, a receiver can preserve and display the
band as the producer's assertion, but should not assume a universal empirical
accuracy or use the band as the sole basis for automated authorization or
safety decisions.
