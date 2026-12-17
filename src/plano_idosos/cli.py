
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import build_plan, demo, grafico
from .web import PAGINA
PORTA = 11540

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, body, ctype="application/json"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/api/health":
            self._send(json.dumps({"ok": True, "agente": "ara1154", "porta": PORTA}))
        elif self.path == "/api/demo":
            self._send(json.dumps(demo()))
        else:
            self._send(PAGINA, "text/html; charset=utf-8")
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            result = build_plan(data.get("goal", "goal"), data.get("baseline", 0),
                                data.get("target", 0), data.get("weeks", 1))
            self._send(json.dumps(result))
        except Exception:
            self._send(json.dumps({"error": "invalid json"}))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    if cmd in ("--version", "version"):
        print("ara1154 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo()))
    elif cmd == "plan":
        path = argv[1] if len(argv) > 1 else "exemplo/plano.json"
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        print(json.dumps(build_plan(data["goal"], data["baseline"], data["target"], data["weeks"])))
    elif cmd == "grafico":
        if len(argv) > 1:
            with open(argv[1], "w", encoding="utf-8") as f:
                f.write(grafico())
        else:
            sys.stdout.write(grafico())
    elif cmd == "serve":
        print(f"ARA 1154 at http://127.0.0.1:{PORTA}")
        HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
    else:
        print("Usage: ara1154 [demo|plan <file>|grafico [file]|serve|--version]")
    return 0
