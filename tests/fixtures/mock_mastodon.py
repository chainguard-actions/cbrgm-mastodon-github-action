#!/usr/bin/env python3
"""Minimal mock Mastodon API used by the act tests.

Usage: mock_mastodon.py <port> <request-log-file>

Handles:
  POST /api/v2/media     -> 200 {"id": "media-<n>", ...}
  POST /api/v1/statuses  -> 200 status JSON, or scheduled-status JSON when
                            the payload contains scheduled_at
Every request is appended to the log file as one JSON line.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(sys.argv[1])
LOG = sys.argv[2]
MEDIA_COUNT = [0]


class Handler(BaseHTTPRequestHandler):
    def _log(self, body):
        entry = {
            "method": self.command,
            "path": self.path,
            "authorization": self.headers.get("Authorization", ""),
            "content_type": self.headers.get("Content-Type", ""),
            "body": body.decode("utf-8", errors="replace"),
        }
        with open(LOG, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def _send(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._log(b"")
        if self.path == "/health":
            self._send(200, {"ok": True})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self._log(body)
        if self.path == "/api/v2/media":
            MEDIA_COUNT[0] += 1
            self._send(200, {"id": "media-%d" % MEDIA_COUNT[0], "type": "unknown",
                             "url": "http://127.0.0.1/media.bin"})
            return
        if self.path == "/api/v1/statuses":
            try:
                payload = json.loads(body or b"{}")
            except Exception:
                self._send(422, {"error": "bad json"})
                return
            if payload.get("scheduled_at"):
                self._send(200, {"id": "sched-777",
                                 "scheduled_at": payload["scheduled_at"]})
            else:
                self._send(200, {"id": "109876543210",
                                 "url": "https://mastodon.example/@tester/109876543210",
                                 "content": payload.get("status", ""),
                                 "visibility": payload.get("visibility", "")})
            return
        self._send(404, {"error": "not found"})

    def log_message(self, *args):
        pass


HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
