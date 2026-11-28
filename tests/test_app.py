import app.main as main
from fastapi.testclient import TestClient

client = TestClient(main.app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_greet_escapes_html():
    response = client.get("/greet/<script>")
    assert response.status_code == 200
    assert "&lt;script&gt;" in response.text


def test_parse_config_returns_sorted_keys():
    response = client.post("/config/parse", json={"text": "b: 1\na: 2\n"})
    assert response.json() == {"keys": ["a", "b"]}


def test_parse_config_rejects_non_mapping():
    assert client.post("/config/parse", json={"text": "- 1\n- 2\n"}).status_code == 422


def test_upstream_uses_requests(monkeypatch):
    monkeypatch.setattr(main, "fetch_json", lambda url: {"url": url})
    assert client.get("/upstream", params={"url": "http://x"}).json() == {"url": "http://x"}
