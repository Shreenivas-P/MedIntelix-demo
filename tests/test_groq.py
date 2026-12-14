from modules.groq_client import GroqClient, GroqUnavailableError


def test_groq_client_requires_api_key(monkeypatch):
    monkeypatch.setattr("modules.groq_client.GROQ_API_KEY", "")
    client = GroqClient(api_key="")
    assert not client.is_configured()
    try:
        client.complete("test")
    except GroqUnavailableError:
        assert True
    else:
        assert False, "Groq request should fail when API key is missing"
