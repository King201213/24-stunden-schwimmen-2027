import json
import threading
import webbrowser
import time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

zustand = {"name": "Johannes", "punkte": 42}

class Handler(SimpleHTTPRequestHandler):

    def _json_response(self, daten, code=200):
        body = json.dumps(daten).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/daten":
            self._json_response(zustand)
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == "/api/daten":
            laenge = int(self.headers.get("Content-Length", 0))
            daten = json.loads(self.rfile.read(laenge))
            print(daten)
            zustand.update(daten)
            self._json_response({"status": "ok", "zustand": zustand})
        else:
            self.send_error(404, "Not Found")

def run_server(port=8000):
    httpd = ThreadingHTTPServer(("", port), Handler)
    print(f"Server läuft auf http://localhost:{port}")
    httpd.serve_forever()

server_thread = threading.Thread(target=run_server, args=(8000,), daemon=True)
server_thread.start()

time.sleep(1)
webbrowser.open("http://localhost:8000/index.html")

input("Drücke Enter, um das Programm zu beenden...\n")