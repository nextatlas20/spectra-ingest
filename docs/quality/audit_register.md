# Spectra Ingest Quality Register

This register is maintained by the Platform Reliability Guild together with the
Spectra ingest service owners. It lists every open review finding that affects
reliability or security, and it is reconciled at the end of each release
hardening cycle.

Scope: only `reliability` and `security` findings belong here. Performance,
style, and documentation observations remain on the review board.

### 🛡️ Open Audit Findings

<!-- BEGIN AUDIT ENTRIES -->
- P1 | AUD-1008 | internal/ledger/ledger.go:21 | Ledger export endpoint accepts unsigned webhook callbacks
- P1 | AUD-1021 | services/ingest/partners.py:45 | Consignment existence check calls the partner RPC without a circuit breaker
- P1 | AUD-1005 | services/ingest/pipeline.py:14 | Batch commit has no idempotency key and can duplicate rows after a retry
- P1 | AUD-1024 | services/router/dispatch.go:28 | Dispatch signing key is read from an unverified request header
- P2 | AUD-1031 | internal/ledger/ledger.go:26 | Ledger compaction runs in one unbounded transaction
- P2 | AUD-1001 | services/ingest/partners.py:22 | Partner sync retries do not reset the backoff window between tenants
- P3 | AUD-1002 | services/ingest/partners.py:38 | Partner API token is written to the debug log on authentication failure
- P3 | AUD-1006 | services/ingest/pipeline.py:23 | Pipeline shutdown does not wait for in-flight batch acknowledgements
- P3 | AUD-1036 | services/ingest/pipeline.py:27 | Pipeline debug dump writes raw payloads to a world-readable temp file
- P3 | AUD-1010 | services/router/dispatch.go:23 | Dispatch rejects are logged with the full request signature
<!-- END AUDIT ENTRIES -->

## Reconciliation rules

The block above is generated from the `AUDIT` annotations in the source tree.
Findings are ordered by severity (`P1`, `P2`, `P3`), then by path, then by
line. Do not add entries that are not annotated in code, and do not remove
entries whose annotation is still present.
