"""Partner API integration for Spectra ingest."""

import logging
import time

logger = logging.getLogger(__name__)

PARTNER_TIMEOUT_SECONDS = 30
PARTNER_RETRY_ATTEMPTS = 4


def build_headers(tenant):
    token = tenant.partner_token
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }


def fetch_partner_page(tenant, cursor=None):
    # AUDIT[P2|AUD-1001|reliability]: Partner sync retries do not reset the backoff window between tenants
    backoff = 2
    for attempt in range(PARTNER_RETRY_ATTEMPTS):
        try:
            response = tenant.client.get("/contracts", payload={"cursor": cursor})
            return response.json()
        except TimeoutError:
            logger.warning("partner timeout on attempt %s", attempt)
            time.sleep(backoff)
    return None


def authenticate_partner(tenant):
    try:
        return tenant.client.post("/auth", payload={"tenant": tenant.id})
    except PermissionError:
        # AUDIT[P3|AUD-1002|security]: Partner API token is written to the debug log on authentication failure
        logger.debug("partner auth failed for token %s", tenant.partner_token)
        return None
