"""Optional loopback replay of the four simulated GET requests. No account needed."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import json
import ssl
import subprocess


def run(exchanges):
    """Serve the fixtures over local HTTPS and verify what curl receives."""
    recordings = {x["headers"]["X-Request-ID"]: x for x in exchanges}

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args):
            pass

        def do_GET(self):
            row = recordings.get(self.headers.get("X-Lab-Replay"))
            if not row or self.path != row["path"]:
                self.send_error(404)
                return
            payload = json.dumps(row["body"]).encode("utf-8")
            self.send_response(row["status"])
            for name, value in row["headers"].items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(payload)

    # A temporary test certificate is trusted by this curl invocation only.
    with TemporaryDirectory() as tmp:
        cert, key = Path(tmp) / "lab.crt", Path(tmp) / "lab.key"
        subprocess.run([
            "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
            "-days", "1", "-subj", "/CN=localhost",
            "-addext", "subjectAltName=IP:127.0.0.1",
            "-keyout", str(key), "-out", str(cert)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(cert, key)
        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            server.socket = context.wrap_socket(server.socket, server_side=True)
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                for tag, record in recordings.items():
                    url = f"https://127.0.0.1:{server.server_port}{record['path']}"
                    # X-Lab-Replay selects an example, it is not a login credential.
                    body = Path(tmp) / "response.json"
                    result = subprocess.run([
                        "curl", "--disable", "--noproxy", "*", "--silent", "--show-error",
                        "--max-time", "5", "--cacert", str(cert),
                        "-H", "Accept: application/json", "-H", f"X-Lab-Replay: {tag}",
                        "--dump-header", "-", "--output", str(body), url
                    ], check=True, capture_output=True, text=True)
                    status, *headers = result.stdout.strip().splitlines()
                    received = dict(h.split(": ", 1) for h in headers)
                    if (int(status.split()[1]) != record["status"]
                            or not record["headers"].items() <= received.items()
                            or json.loads(body.read_text(encoding="utf-8")) != record["body"]):
                        raise ValueError(f"Response mismatch for {tag}")
                    print(f"HTTPS  {tag}  GET {record['path']}  {status}")
            finally:
                server.shutdown()
                thread.join()
