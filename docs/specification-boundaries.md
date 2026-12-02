# Draft-03 boundaries deliberately not invented by the implementation

The reference implementation follows `draft-c4tz-marc-03` and does not create
new protocol semantics where the draft is silent. The following cases are
therefore handled conservatively:

- `secondary_source` equal to `primary_source` produces a reference warning but
  is not made invalid by the draft-03 validator;
- `parent_decision_id` equal to `decision_id` produces a reference warning;
- `iteration` greater than `max_iterations` produces a reference warning, while
  actual loop enforcement remains behavioral evidence;
- `max_iterations: 0` is not assigned a new meaning by the validator;
- `remediability: "none"` is not expanded into unavailable, prohibited, or
  ineffective subcategories;
- no new remediability value is invented for `DELIBERATE`;
- no MARC-specific signature format is defined; and
- the A2A lifecycle fixture is not represented as an adopted A2A extension.

These are explicit scope boundaries, not hidden validator behavior. A later
Internet-Draft revision can change them; such a change requires new vectors and
a new implementation version.
