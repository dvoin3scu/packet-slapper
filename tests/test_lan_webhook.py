"""Fork patch: http:// webhooks are allowed only for receivers on the local network."""
import logging
import pytest


@pytest.mark.parametrize("url", [
    "https://discord.com/api/webhooks/1/abc",
    "http://192.168.1.50:8099/hook/discord?token=x",
    "http://10.0.0.5/hook",
    "http://172.18.0.7:8099/hook/discord",
    "http://127.0.0.1:8099/x",
    "http://localhost:8099/x",
    "http://push:8099/hook/discord",
    "http://nas.local/hook",
    "http://relay.home.arpa/hook",
    "HTTP://192.168.1.50/hook",
])
def test_allowed(env, url):
    assert env().ps._webhook_url_allowed(url)


@pytest.mark.parametrize("url", [
    "http://discord.com/api/webhooks/1/abc",
    "http://203.0.113.5/hook",
    "http://8.8.8.8/hook",
    "http://example.org/hook",
    "ftp://192.168.1.50/hook",
    "file:///etc/passwd",
    "192.168.1.50:8099/hook",
    "https://",
    "http://",
])
def test_rejected(env, url):
    assert not env().ps._webhook_url_allowed(url)


def test_public_http_is_not_posted(env, monkeypatch):
    e = env()
    called = []
    monkeypatch.setattr(e.ps.urllib.request, "urlopen", lambda *a, **k: called.append(a))
    assert e.ps._post_to_discord("http://example.org/hook", "hi", logging.getLogger("t")) is False
    assert called == []


def test_lan_http_is_posted(env, monkeypatch):
    e = env()
    sent = []

    class Resp:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    monkeypatch.setattr(e.ps.urllib.request, "urlopen", lambda req, timeout=None: sent.append(req) or Resp())
    assert e.ps._post_to_discord("http://192.168.1.50:8099/hook/discord", "hi", logging.getLogger("t")) is True
    assert sent[0].full_url == "http://192.168.1.50:8099/hook/discord"
