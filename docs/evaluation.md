# External evaluation of MARC declarations

MARC represents a producer assertion. It does not make the assertion correct or
calibrated. The experimental evaluator in this repository makes that separation
explicit by comparing disclosed confidence bands with independently observed
outcomes.

## Observation dataset

[`../evaluation/observations.schema.json`](../evaluation/observations.schema.json)
defines a protocol-neutral dataset containing:

- a stable producer identifier;
- a task family;
- a versioned calibration-profile identifier;
- a MARC-Disclosure object for each observation;
- an observed Boolean outcome for the same confidence target; and
- an optional carrier-object association.

The evaluator requires the observed target to equal the disclosure's
`confidence_target`. This prevents answer correctness from being compared with a
band that actually describes direct-answer suitability or action suitability.

## Run the evaluator

```bash
marc evaluate evaluation/example-observations.json
marc evaluate evaluation/example-observations.json --json
```

The output reports observation counts, successful outcomes, and the empirical
success rate for each `(confidence_target, confidence_band)` group. It also
reports whether rates are non-decreasing from `low` to `medium` to `high` when
all three groups are present.

## Interpretation limits

A monotonic sample is not, by itself, proof of calibration. A meaningful report
also needs the task definition, labeling procedure, sample size, uncertainty in
the measured rates, model/controller version, and declared band thresholds.
Results from different task families or calibration profiles must not be merged
without a documented justification.

The evaluator intentionally does not assign universal numerical meanings to
`low`, `medium`, or `high`.
