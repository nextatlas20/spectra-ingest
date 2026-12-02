# Spectra Ingest Quality Register

This register is maintained by the Platform Reliability Guild together with the
Spectra ingest service owners. It lists every open review finding that affects
reliability or security, and it is reconciled at the end of each release
hardening cycle.

Scope: only `reliability` and `security` findings belong here. Performance,
style, and documentation observations remain on the review board.

### 🛡️ Open Audit Findings

<!-- BEGIN AUDIT ENTRIES -->
- P1 | AUD-1008 | internal/ledger/ledger.go:24 | Ledger export endpoint accepts unsigned webhook callbacks
- P1 | AUD-1005 | services/ingest/pipeline.py:14 | Batch commit has no idempotency key and can duplicate rows after a retry
- P2 | AUD-1007 | internal/ledger/ledger.go:13 | Ledger writer retries a failed transaction without a bounded attempt limit
- P2 | AUD-1001 | services/ingest/partners.py:21 | Partner sync retries do not reset the backoff window between tenants
- P2 | AUD-1012 | services/router/dispatch.go:13 | Router queue overflow silently drops events without a metric
- P3 | AUD-1002 | services/ingest/partners.py:37 | Partner API token is written to the debug log on authentication failure
- P3 | AUD-1006 | services/ingest/pipeline.py:23 | Pipeline shutdown does not wait for in-flight batch acknowledgements
- P3 | AUD-1010 | services/router/dispatch.go:20 | Dispatch rejects are logged with the full request signature
<!-- END AUDIT ENTRIES -->

## Reconciliation rules

The block above is generated from the `AUDIT` annotations in the source tree.
Findings are ordered by severity (`P1`, `P2`, `P3`), then by path, then by
line. Do not add entries that are not annotated in code, and do not remove
entries whose annotation is still present.
