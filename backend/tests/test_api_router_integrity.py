"""API router registration integrity tests."""

from app.api.v1.router import api_router


def test_api_router_registers_expected_route_groups() -> None:
    mounted_prefixes = {route.path for route in api_router.routes if hasattr(route, "path")}

    assert "/api/v1/health" in mounted_prefixes
    assert any(path.startswith("/api/v1/admin/connectors") for path in mounted_prefixes)
    assert any(path.startswith("/api/v1/admin/ingestion") for path in mounted_prefixes)
    assert any(path.startswith("/api/v1/companies") for path in mounted_prefixes)
    assert any(path.startswith("/api/v1/macro") for path in mounted_prefixes)
