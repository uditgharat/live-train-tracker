#!/usr/bin/env python3
"""Small same-origin proxy for the RailRadar live train API."""
import json
import os
import re
import time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
API_BASE = "https://api.railradar.in/v1/trains/{}/live"
CACHE_SECONDS = 60
_cache = {}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self.send_json(200, {"ok": True, "apiKeyConfigured": bool(os.environ.get("RAILRADAR_API_KEY", "").strip())})
            return
        if parsed.path == "/api/live":
            self.handle_live(parse_qs(parsed.query))
            return
        if parsed.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def handle_live(self, query):
        train = (query.get("train") or [""])[0].strip()
        if not re.fullmatch(r"[0-9A-Za-z _/-]{1,20}", train):
            self.send_json(400, {"error": "Invalid train number."})
            return
        key = os.environ.get("RAILRADAR_API_KEY", "").strip()
        if not key:
            self.send_json(503, {"error": "API key not configured. Set RAILRADAR_API_KEY and restart the backend."})
            return
        cached = _cache.get(train)
        if cached and time.time() - cached[0] < CACHE_SECONDS:
            self.send_json(cached[1], cached[2])
            return
        url = API_BASE.format(quote(train, safe=""))
        req = Request(url, headers={"Authorization": "Bearer " + key, "Accept": "application/json", "User-Agent": "LiveTrainTracker/1.0"})
        try:
            with urlopen(req, timeout=20) as response:
                status = response.status
                payload = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            status = exc.code
            try:
                payload = json.loads(exc.read().decode("utf-8"))
            except Exception:
                payload = {"error": "RailRadar returned HTTP {}".format(status)}
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            self.send_json(502, {"error": "Could not contact RailRadar: {}".format(exc)})
            return
        if status == 200:
            _cache[train] = (time.time(), status, payload)
        self.send_json(status, payload)

    def log_message(self, fmt, *args):
        print("{} - {}".format(self.log_date_time_string(), fmt % args))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print("Live Train Tracker: http://0.0.0.0:{}".format(port))
    print("API key configured: {}".format(bool(os.environ.get("RAILRADAR_API_KEY", "").strip())))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
