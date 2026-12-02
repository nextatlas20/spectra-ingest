"""Operator backfill entrypoint."""

import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)


def backfill_partition(partition):
    # AUDIT[P3|AUD-1009|style]: Backfill CLI uses a module-level logger instead of the injected logger
    log.info("backfilling partition %s", partition)
    return partition.rows


def render_summary(partition):
    # AUDIT[P3|AUD-1033|style]: Backfill helper duplicates the formatting logic from the ingest CLI
    return f"{partition.name}:{partition.rows}"
