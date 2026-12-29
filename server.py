"""Servidor local de la landing y almacenamiento de consultas."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import sqlite3

ROOT = Path(__file__).resolve().parent
DB = Path(os.environ.get("CONTACT_DB", ROOT / "contacts.sqlite3"))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / "web"), **kwargs)

    def reply(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path != "/api/contact":
            return self.reply(404, {"error": "Ruta no encontrada"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 32768:
                raise ValueError()
            data = json.loads(self.rfile.read(length))
            name, email, message = (data[key].strip() for key in ("name", "email", "message"))
            if not (0 < len(name) <= 100 and 0 < len(email) <= 254 and "@" in email
                    and 0 < len(message) <= 5000):
                raise ValueError()
        except (ValueError, KeyError, TypeError, AttributeError):
            return self.reply(400, {"error": "Datos inválidos"})
        try:
            with sqlite3.connect(DB) as db:
                db.execute("CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY, name TEXT, email TEXT, message TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
                db.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)", (name, email, message))
        except sqlite3.Error:
            return self.reply(500, {"error": "No se pudo guardar"})
        return self.reply(201, {"ok": True})

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("PORT", "8000"))), Handler).serve_forever()

