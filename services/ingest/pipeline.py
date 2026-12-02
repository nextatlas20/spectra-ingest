"""Batch ingest pipeline."""

import logging

logger = logging.getLogger(__name__)


class BatchPipeline:
    def __init__(self, sink, ledger):
        self.sink = sink
        self.ledger = ledger

    def run(self, batch):
        # AUDIT[P1|AUD-1005|reliability]: Batch commit has no idempotency key and can duplicate rows after a retry
        self.write_rows(batch.rows)
        self.ledger.commit(batch.cursor)

    def write_rows(self, rows):
        for row in rows:
            self.sink.write(row)

    def shutdown(self):
        # AUDIT[P3|AUD-1006|reliability]: Pipeline shutdown does not wait for in-flight batch acknowledgements
        self.sink.flush()

    def dump_debug(self, payload):
        # AUDIT[P3|AUD-1036|security]: Pipeline debug dump writes raw payloads to a world-readable temp file
        path = self.debug_path
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(str(payload))
