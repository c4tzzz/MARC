# Working source for draft-c4tz-marc-04

This directory contains the unpublished working source for the next MARC revision.
The root RFCXML file uses XInclude so that each normative section can be reviewed
without one very large generated file.

Build a submission-ready single XML file:

```bash
python draft/build.py
```

Then run the normal Internet-Draft checks, for example:

```bash
xml2rfc --text draft/draft-c4tz-marc-04.expanded.xml
xml2rfc --html draft/draft-c4tz-marc-04.expanded.xml
```

Before submission, verify the expanded source with the current `xml2rfc`,
`idnits`, and the IETF submission checker. The file is deliberately marked as
working material until those checks and an editorial review are complete.
