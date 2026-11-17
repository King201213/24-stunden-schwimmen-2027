
import socket  # Importiert die Netzwerkfunktionen für die lokale IP-Ermittlung.
import json  # Ermöglicht das Lesen und Schreiben von JSON-Dateien.
import os  # Wird für Dateiprüfungen und Dateiverarbeitung benötigt.
import threading  # Ermöglicht parallele Verarbeitung von HTTP-Anfragen.
import webbrowser  # Öffnet die Seite im Standardbrowser.
import time  # Wartet kurz, bevor der Browser geöffnet wird.
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler  # Baut den Webserver auf.

lock = threading.Lock()  # Verhindert, dass zwei Threads gleichzeitig in die Datei schreiben.

if not os.path.exists("bahnen.json"):  # Erstellt die JSON-Datei, falls sie noch nicht existiert.
    with open("bahnen.json", "w", encoding="utf-8") as f:
        json.dump(  # Speichert die Standardstruktur mit 999 Einträgen.
            {str(i): {"bahnen": 0, "name": "", "gruppe": ""} for i in range(1, 1000)},
            f,
            indent=2,
            ensure_ascii=False,
        )


class Handler(SimpleHTTPRequestHandler):  # Verarbeitet HTTP-Anfragen wie Dateien und API-Calls.

    def _json_response(self, daten, code=200):  # Sendet eine JSON-Antwort mit gegebenem HTTP-Status.
        body = json.dumps(daten).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # Liefert normale Seiten und Dateien wie HTML, CSS und JS aus.
        super().do_GET()

    def do_POST(self):  # Verarbeitet API-Requests für Datenabfrage und -speicherung.
        laenge = int(self.headers.get("Content-Length", 0))  # Liest, wie viele Bytes im Request-Körper sind.
        daten = json.loads(self.rfile.read(laenge))  # Konvertiert die JSON-Daten in ein Python-Objekt.

        if self.path == "/api/daten":  # Endpoint zum Hinzufügen neuer Bahnen.
            print({i: n for i, n in enumerate(daten["bahnen"]) if n})  # Zeigt nur Einträge mit Wert > 0 in der Konsole an.

            with lock:  # Schützt den Dateizugriff vor gleichzeitigen Schreibvorgängen.
                with open("bahnen.json", "r", encoding="utf-8") as f:
                    personen = json.load(f)
                for i in range(999):  # Erhöht für jede Person den Wert im Feld "bahnen".
                    personen[str(i + 1)]["bahnen"] += daten["bahnen"][i]
                with open("bahnen.json", "w", encoding="utf-8") as f:
                    json.dump(personen, f, indent=2, ensure_ascii=False)  # Speichert die aktualisierten Daten wieder.

            self._json_response({"status": "ok", "nachricht": "Daten erhalten"})  # Gibt Erfolg an den Client zurück.

        elif self.path == "/api/abfrage":  # Endpoint zum Abfragen der Daten einer Person.
            nr = str(daten.get("person"))  # Wandelt die Personennummer in einen String um.
            with lock:  # Schützt die Lesereihenfolge beim Zugriff auf die Datei.
                with open("bahnen.json", "r", encoding="utf-8") as f:
                    personen = json.load(f)

            if nr in personen:  # Prüft, ob die angefragte Person existiert.
                self._json_response(personen[nr])  # Gibt die gespeicherten Daten der Person zurück.
            else:
                self._json_response({"fehler": "Person nicht gefunden"}, code=404)  # Fehlermeldung bei unbekannter Nummer.

        elif self.path == "/api/neue_person":
            name = str(daten.get("name", "")).strip()
            gruppe = str(daten.get("gruppe", "")).strip()
            if not name:
                self._json_response({"fehler": "Name fehlt"}, code=400)
            else:

                with lock:
                    with open("bahnen.json","r",encoding="utf-8") as f:
                        personen = json.load(f)
                    nr = None
                    for i in range(1,1000):
                        if personen[str(i)]["name"] == "":
                            personen[str(i)]["name"] = name
                            personen[str(i)]["gruppe"] = gruppe
                            nr = i
                            break
                if nr is not None:
                    with open("bahnen.json", "w", encoding="utf-8") as f:
                        json.dump(personen, f, indent=2, ensure_ascii=False)
                if nr is None:
                    self._json_response({"fehler": "Keine freie Startnummer mehr"}, code=409)
                else:
                    self._json_response({"status": "ok", "nummer": nr, "name": name})
        elif self.path == "/api/person_entfernen":  # Endpoint zum Abfragen der Daten einer Person.
            nr = str(daten.get("person"))  # Wandelt die Personennummer in einen String um.
            with lock:  # Schützt die Lesereihenfolge beim Zugriff auf die Datei.
                with open("bahnen.json", "r", encoding="utf-8") as f:
                    personen = json.load(f)

            if nr in personen:  # Prüft, ob die angefragte Person existiert.
                self._json_response(personen[nr])  # Gibt die gespeicherten Daten der Person zurück.
                personen[nr]["name"] = ""
                personen[nr]["gruppe"] = ""
                personen[nr]["bahnen"] = "0"
            else:
                self._json_response({"fehler": "Person nicht gefunden"}, code=404)  # Fehlermeldung bei unbekannter Nummer.
            with open("bahnen.json", "w", encoding="utf-8") as f:
                json.dump(personen, f, indent=2, ensure_ascii=False)

        else:
            self.send_error(404, "Not Found")  # Standardantwort für unbekannte Endpunkte.


def run_server(port=8000):  # Startet den HTTP-Server auf dem angegebenen Port.
    httpd = ThreadingHTTPServer(("", port), Handler)  # Erstellt den multithreaded Server.
    print(f"Server läuft auf http://localhost:{port}")  # Gibt die lokale URL aus.
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]  # Ermittelt die lokale IP im Netzwerk.

    print(f"Auf diesem PC: http://localhost:{port}")  # Ausgabe für den lokalen Zugriff.
    print(f"Im selben WLAN: http://{ip}:{port}")  # Ausgabe für den Zugriff im selben Netzwerk.
    httpd.serve_forever()  # Server läuft dauerhaft, bis das Programm beendet wird.


server_thread = threading.Thread(target=run_server, args=(8000,), daemon=True)  # Startet den Server im Hintergrund.
server_thread.start()

time.sleep(1)  # Wartet kurz, damit der Server sicher gestartet ist.
webbrowser.open("http://localhost:8000/index.html")  # Öffnet die Startseite automatisch im Browser.

input("Drücke Enter, um das Programm zu beenden...\n")  # Warten auf Benutzer-Input, bevor das Programm endet.
