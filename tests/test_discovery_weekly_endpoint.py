from pathlib import Path


def test_discovery_weekly_loader_uses_backend_route_name():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert "const response = await fetch('/api/discover/discovery-weekly');" in script
