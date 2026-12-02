# spectra-ingest

Spectra ingest is the batch ingestion service for the platform data lake. The
repository contains the ingest pipeline, the partner integration worker, the
event router, and the ledger writer.

## Branches

- `main` is the current production baseline.
- Release branches are cut from `main` and carry the hardening work for the
  upcoming deployment window.

## Quality

Open reliability and security findings are tracked in
`docs/quality/audit_register.md`. Inline review annotations use the
`AUDIT[severity|id|category]` form in source comments.
