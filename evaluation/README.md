# MARC external-outcome evaluation

This directory contains an experimental, protocol-neutral fixture for comparing
MARC confidence declarations with independently observed outcomes.

- `observations.schema.json` defines the dataset shape.
- `example-observations.json` is a small executable example.

Run:

```bash
marc evaluate evaluation/example-observations.json
```

The result reports empirical rates for the supplied sample. It does not certify
calibration or assign universal numerical meanings to confidence bands. See
[`../docs/evaluation.md`](../docs/evaluation.md).
