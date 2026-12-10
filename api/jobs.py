"""GET /jobs?city=Pune&q=analyst[&all=1] -> JSON, newest first.
Run locally: python api/jobs.py  (port 8000). On Vercel, `handler` is the function."""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from jobfeed.feed import load, search

JOBS = load(os.path.join(ROOT, "data", "jobs.json"))

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path.rstrip("/") not in ("/jobs", "/api/jobs"):
            return self._send(404, {"error": "use GET /jobs?city=Pune&q=analyst"})
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        jobs = search(JOBS, city=q.get("city"), role_contains=q.get("q"), fresher_only=q.get("all") != "1")
        self._send(200, {"count": len(jobs), "jobs": jobs})

    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"http://localhost:{port}/jobs?city=Pune&q=analyst")
    HTTPServer(("0.0.0.0", port), handler).serve_forever()
