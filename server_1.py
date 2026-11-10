
import socket
import json
import os
import threading
import webbrowser
import time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

lock = threading.Lock()      # verhindert, dass zwei Anfragen gleichzeitig die Datei schreiben

# Datei anlegen, falls es sie noch nicht gibt (Schlüssel "1" bis "999", je mit bahnen, name, gruppe)
if not os.path.exists("bahnen.json"):
    with open("bahnen.json", "w", encoding="utf-8") as f:
        json.dump({str(i): {"bahnen": 0, "name": "", "gruppe": ""} for i in range(1, 1000)},
                  f, indent=2, ensure_ascii=False)


class Handler(SimpleHTTPRequestHandler):

    def _json_response(self, daten, code=200):
        body = json.dumps(daten).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        super().do_GET()                     # nur normale Dateien (index.html, scrips.js)

    def do_POST(self):
        laenge = int(self.headers.get("Content-Length", 0))
        daten = json.loads(self.rfile.read(laenge))

        if self.path == "/api/daten":        # OK-Knopf: neue Bahnen addieren
            print({i: n for i, n in enumerate(daten["bahnen"]) if n})   # nur Stellen mit Wert

            with lock:
                with open("bahnen.json", "r", encoding="utf-8") as f:
                    personen = json.load(f)
                for i in range(999):
                    personen[str(i+1)]["bahnen"] += daten["bahnen"][i]   # nur das Feld "bahnen" erhöhen
                with open("bahnen.json", "w", encoding="utf-8") as f:
                    json.dump(personen, f, indent=2, ensure_ascii=False)

            self._json_response({"status": "ok", "nachricht": "Daten erhalten"})

        elif self.path == "/api/abfrage":    # Anzeigen-Knopf: Daten einer Person nachschauen
            nr = str(daten.get("person"))
            with lock:
                with open("bahnen.json", "r", encoding="utf-8") as f:
                    personen = json.load(f)

            if nr in personen:
                self._json_response(personen[nr])      # alle Felder: bahnen, name, gruppe
            else:
                self._json_response({"fehler": "Person nicht gefunden"}, code=404)

        else:
            self.send_error(404, "Not Found")


def run_server(port=8000):
    httpd = ThreadingHTTPServer(("", port), Handler)
    print(f"Server läuft auf http://localhost:{port}")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]

    print(f"Auf diesem PC: http://localhost:{port}")
    print(f"Im selben WLAN: http://{ip}:{port}")
    httpd.serve_forever()
    


server_thread = threading.Thread(target=run_server, args=(8000,), daemon=True)
server_thread.start()

time.sleep(1)
webbrowser.open("http://localhost:8000/index.html")


input("Drücke Enter, um das Programm zu beenden...\n")