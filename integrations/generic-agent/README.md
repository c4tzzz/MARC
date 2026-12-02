# Synthetic generic-agent boundary example

This executable example shows where MARC begins and ends without depending on an
agent framework:

```text
request -> synthetic host assessment -> MARC-Core -> validation -> disclosure
```

The assessment values are deliberately hard-coded heuristics for demonstration.
They are **not** a confidence estimator, calibration method, safety classifier,
or recommended production controller. MARC defines the interoperable meaning of
a supplied assertion, not how the host derives it.

```bash
python integrations/generic-agent/example.py
```
