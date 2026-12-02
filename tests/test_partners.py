"""Tests for the partner integration worker."""

from services.ingest.partners import build_headers


def test_build_headers_contains_bearer_token():
    tenant = type("Tenant", (), {"partner_token": "abc"})()
    headers = build_headers(tenant)
    assert headers["Authorization"] == "Bearer abc"
    assert headers["Content-Type"] == "application/json"
