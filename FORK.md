# dvoin3scu fork of Packet Slapper

One patch on top of upstream [write-erase/packet-slapper](https://github.com/write-erase/packet-slapper):

- **Webhook over http:// on the LAN.** Upstream only posts to `https://` webhooks, which is right for Discord.
  This fork also accepts `http://` when the host is on the local network (RFC 1918 / IPv6 ULA, loopback,
  link-local, a single-label Docker service name, or a `.local` / `.lan` / `.internal` / `.home.arpa` name),
  so a self-hosted Discord-compatible relay can receive the posts. Public `http://` URLs are still refused.
  See `_webhook_url_allowed` in `plugin.py` and `tests/test_lan_webhook.py`.

Version: upstream version plus `-lan.N` (e.g. `2.3.0-lan.1`).

Install in Dispatcharr: My Plugins → import the zip of branch `main`
(`https://github.com/dvoin3scu/packet-slapper/archive/refs/heads/main.zip`).
