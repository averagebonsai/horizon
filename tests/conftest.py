import pytest


@pytest.fixture(autouse=True)
def set_env(monkeypatch):
    monkeypatch.setenv("RESEND_API_KEY", "test_key")
    monkeypatch.setenv("FROM_EMAIL", "onboarding@resend.dev")
    monkeypatch.setenv("UNSUBSCRIBE_BASE_URL", "https://example.com")
    monkeypatch.setenv("MODEL_API_KEY", "test_model_api")
    monkeypatch.setenv("NEON_DATABASE_URL", "postgresql://user:pass@localhost/db")
