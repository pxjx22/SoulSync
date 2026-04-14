from pathlib import Path


def test_your_artists_uses_active_discovery_source_helper():
    web_server = Path(__file__).resolve().parents[1] / "web_server.py"
    text = web_server.read_text()

    your_artists_start = text.index("def get_your_artists():")
    your_artists_all_start = text.index("def get_your_artists_all():")
    refresh_start = text.index("def refresh_your_artists():")

    get_your_artists_block = text[your_artists_start:your_artists_all_start]
    get_your_artists_all_block = text[your_artists_all_start:refresh_start]

    assert "active_source = _get_active_discovery_source()" in get_your_artists_block
    assert (
        "active_source = _get_active_discovery_source()" in get_your_artists_all_block
    )


def test_your_artists_normalizes_unsupported_discovery_sources():
    web_server = Path(__file__).resolve().parents[1] / "web_server.py"
    text = web_server.read_text()

    assert "source_aliases = {'hydrabase': 'itunes'}" in text
    assert "active_source = source_aliases.get(active_source, active_source)" in text
    assert "if active_source not in supported_sources:" in text
    assert "active_source = 'itunes'" in text
