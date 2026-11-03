from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading
import webbrowser
import time
def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print(f"Server läuft auf http://localhost:{port}")
    httpd.serve_forever()

# Im Hintergrund-Thread starten, damit das Hauptprogramm weiterläuft
server_thread = threading.Thread(target=run_server, args=(8000,), daemon=True)
server_thread.start()

time.sleep(1)

webbrowser.open("http://localhost:8000/index.html")

# Hier kann weiterer Python-Code ausgeführt werden
input("Drücke Enter, um das Programm zu beenden...\n")


