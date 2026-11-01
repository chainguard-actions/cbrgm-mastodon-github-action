#!/usr/bin/env python3
"""Minimal mock Mastodon API server for testing.

Usage: mock_mastodon.py <port> <log-file> [status-code]

Every request is appended to <log-file> as one JSON line containing the
method, path, Authorization header, content type and body. Responds to:
  POST /api/v1/statuses  -> status JSON (or scheduled status JSON)
  POST /api/v2/media     -> media attachment JSON (200)
If status-code is given and != 200, all requests get that code.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(sys.argv[1])
LOG = sys.argv[2]
FORCE_CODE = int(sys.argv[3]) if len(sys.argv) > 3 else 200
media_counter = [0]


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _record(self, body):
        with open(LOG, "a") as f:
            f.write(json.dumps({
                "method": self.command,
                "path": self.path,
                "auth": self.headers.get("Authorization", ""),
                "content_type": self.headers.get("Content-Type", ""),
                "body": body.decode("utf-8", "replace"),
            }) + "\n")

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"ok": True})
            return
        self._record(b"")
        if self.path.startswith("/api/v1/media/"):
            mid = self.path.rsplit("/", 1)[-1]
            self._send(200, {"id": mid, "type": "image", "url": "https://mock.example/m/" + mid})
            return
        self._send(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self._record(body)
        if FORCE_CODE != 200:
            self._send(FORCE_CODE, {"error": "The access token is invalid"})
            return
        if self.path == "/api/v2/media":
            media_counter[0] += 1
            mid = "media-%d" % media_counter[0]
            self._send(200, {"id": mid, "type": "image", "url": "https://mock.example/m/" + mid})
            return
        if self.path == "/api/v1/statuses":
            try:
                payload = json.loads(body or b"{}")
            except Exception:
                payload = {}
            if payload.get("scheduled_at"):
                self._send(200, {"id": "sched-424242", "scheduled_at": payload["scheduled_at"]})
            else:
                self._send(200, {
                    "id": "109876543210",
                    "url": "https://mock.example/@tester/109876543210",
                    "content": payload.get("status", ""),
                    "visibility": payload.get("visibility", ""),
                })
            return
        self._send(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        sys.stderr.write("mock: " + (fmt % args) + "\n")


HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
