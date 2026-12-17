import json
import os
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from service.duedate import due_date

VERSION = "1.1.0"


def respond(path):
    url = urlparse(path)
    if url.path == "/health":
        return 200, {"status": "ok", "colour": os.getenv("COLOUR", "none"), "version": VERSION}
    if url.path == "/due-date":
        try:
            received = date.fromisoformat(parse_qs(url.query)["received"][0])
        except (KeyError, ValueError):
            return 400, {"error": "received must look like 2027-01-04"}
        return 200, {"received": str(received), "decision_due": str(due_date(received))}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = respond(self.path)
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
