from pathlib import Path


def test_artist_discography_updates_source_override_from_backend_response():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert (
        "artistsPageState.sourceOverride = data.source || artistsPageState.sourceOverride;"
        in script
    )


def test_bulk_discography_request_carries_source_context():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert (
        "source: artistsPageState.sourceOverride || artistDetailPageState.sourceOverride || ''"
        in script
    )
    assert (
        "plugin: artistsPageState.pluginOverride || artistDetailPageState.pluginOverride || ''"
        in script
    )


def test_bulk_discography_request_falls_back_to_artist_detail_source_context():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert (
        "source: artistsPageState.sourceOverride || artistDetailPageState.sourceOverride || ''"
        in script
    )
    assert (
        "plugin: artistsPageState.pluginOverride || artistDetailPageState.pluginOverride || ''"
        in script
    )


def test_bulk_discography_backend_uses_source_context():
    web_server = (Path(__file__).resolve().parents[1] / "web_server.py").read_text()

    assert 'source_override = data.get("source", "")' in web_server
    assert 'plugin_override = data.get("plugin", "").lower()' in web_server
    assert 'elif source_override == "deezer":' in web_server


def test_artist_detail_loader_uses_source_aware_discography_endpoint():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert (
        "const response = await fetch(`/api/artist-detail/${artistId}?metadata_only=1`);"
        in script
    )
    assert (
        "await loadArtistDiscography(artistId, artistName, artistDetailPageState.sourceOverride, artistDetailPageState.pluginOverride);"
        in script
    )


def test_artist_detail_seeds_source_override_from_metadata_ids():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert "if (String(data.artist.deezer_id || '') === String(artistId)) {" in script
    assert "artistDetailPageState.sourceOverride = 'deezer';" in script


def test_artist_detail_continues_when_metadata_lookup_fails():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert "let data = null;" in script
    assert "if (response.ok) {" in script
    assert "Artist metadata unavailable for" in script
    assert (
        "await loadArtistDiscography(artistId, artistName, artistDetailPageState.sourceOverride, artistDetailPageState.pluginOverride);"
        in script
    )


def test_sidebar_library_artist_click_uses_source_aware_flow_for_non_spotify_tabs():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    assert "if (_activeSearchSource && _activeSearchSource !== 'spotify') {" in script
    assert "await selectArtistForDetail(artist, {" in script


def test_artists_page_search_stores_and_propagates_provider():
    script = (
        Path(__file__).resolve().parents[1] / "webui" / "static" / "script.js"
    ).read_text()

    # Provider is captured from API response and stored on page state
    assert "const searchSource = data.provider || null;" in script
    assert "artistsPageState.searchSource = searchSource;" in script

    # Source is included in each result so card click can use it
    assert "source: searchSource," in script

    # Card click passes source to selectArtistForDetail
    assert "const src = results[index].source || artistsPageState.searchSource || null;" in script
    assert "selectArtistForDetail(results[index], { source: src });" in script

    # lazyLoadArtistImages accepts and uses source for image URLs
    assert "async function lazyLoadArtistImages(container, source)" in script
    assert "if (!source) source = artistsPageState.searchSource || null;" in script


def test_detect_provider_uses_actual_fallback_client_type():
    """_detect_provider must inspect the actual _fallback client class, not the config
    string, so that metadata.fallback_source='spotify' (misconfiguration that resolves
    to iTunes) still reports 'itunes' and not 'spotify'."""
    import sys, os
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    src = Path(__file__).resolve().parents[1] / "web_server.py"
    text = src.read_text()
    assert "isinstance(fallback, DeezerClient)" in text
    assert "return 'itunes'" in text
