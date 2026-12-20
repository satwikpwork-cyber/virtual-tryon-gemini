import pytest

from app.core.config import Settings
from app.core.exceptions import ConfigurationError


def test_fake_providers_need_no_keys() -> None:
    settings = Settings(_env_file=None, gemini_provider="fake", video_provider="fake")
    assert settings.configuration_errors() == []


def test_google_provider_requires_api_key() -> None:
    settings = Settings(_env_file=None, gemini_provider="google", video_provider="fake")
    assert any("GEMINI_API_KEY" in error for error in settings.configuration_errors())


def test_vertex_requires_project_id() -> None:
    settings = Settings(
        _env_file=None,
        gemini_provider="google",
        gemini_use_vertex=True,
        video_provider="fake",
    )
    assert any("GEMINI_PROJECT_ID" in error for error in settings.configuration_errors())


def test_veo_requires_api_key() -> None:
    settings = Settings(_env_file=None, gemini_provider="fake", video_provider="veo")
    assert any("VIDEO_PROVIDER" in error for error in settings.configuration_errors())


def test_create_app_fails_fast_on_missing_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from app import main

    bad = Settings(_env_file=None, gemini_provider="google", video_provider="fake")
    monkeypatch.setattr(main, "get_settings", lambda: bad)
    with pytest.raises(ConfigurationError, match="GEMINI_API_KEY"):
        main.create_app()
