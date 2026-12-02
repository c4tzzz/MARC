# Architecture

This repository implements `draft-c4tz-marc-03`, an individual Internet-Draft
with intended status Experimental. It is not a separate specification.

## Boundary of responsibility

MARC starts **after** a host controller has assessed a decision point. The host
is responsible for gathering context, applying policy, deriving any estimates,
and selecting an action. MARC gives the resulting assertion a common shape.

```mermaid
flowchart LR
    R[Request and host context] --> H[Host controller]
    H --> A[Assessment and policy]
    A --> C[MARC-Core assertion]
    C --> V[Validate]
    V --> X[Execute, reassess, log, or carry]
    C --> P[Project]
    P --> D[MARC-Disclosure]
    D --> U[Receiver or user interface]
```

The repository does not provide a confidence estimator, safety classifier,
policy engine, transport, or task runtime.

## Decision lifecycle

At each decision point the controller can emit one MARC-Core record. A
`RETRIEVE`, `TOOL`, or `DELIBERATE` action can lead to another decision point
and another record. `decision_id` and `parent_decision_id`, or an equivalent
carrier correlation mechanism, relate those records.

Controllers that permit repeated transitions are responsible for enforcing the
loop bounds or termination criteria required by the draft. A validator can
check the shape of declared loop fields but cannot prove that execution stops.

## Repository layers

1. JSON Schemas provide machine-readable structural validation aids.
2. Python and TypeScript validators implement deterministic errors and the
   supported recommendation-level warnings.
3. Projection functions map a valid MARC-Core assertion to MARC-Disclosure.
4. Common vectors require the two implementations to agree.
5. Carrier fixtures test association with messages or artifacts without
   defining a transport protocol.

## Extension handling

Fields beginning with `x_` are accepted by the strict reference validators and
schemas as private extensions. Other unknown fields are rejected by this
reference profile. This repository behavior must not be interpreted as adding a
normative requirement beyond the Internet-Draft.
