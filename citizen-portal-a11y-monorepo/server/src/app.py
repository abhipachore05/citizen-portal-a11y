import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

DB_PATH = "feedback.db"


def init_db(db_path=DB_PATH):
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL
            )"""
        )


def handle_feedback_submission(raw_body, db_path=DB_PATH):
    try:
        data = json.loads(raw_body.decode("utf-8") or "{}")
    except json.JSONDecodeError:
        return 400, {"error": "Invalid JSON body."}

    title = str(data.get("title", "")).strip()
    category = str(data.get("category", "accessibility")).strip() or "accessibility"
    description = str(data.get("description", "")).strip()

    if not title or not description:
        return 400, {"error": "Both title and description are required."}

    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO feedback (title, category, description) VALUES (?, ?, ?)",
            (title, category, description),
        )
        record_id = cursor.lastrowid

    return 201, {"id": record_id, "title": title, "category": category}


class FeedbackAPIHandler(BaseHTTPRequestHandler):
    def _write_json(self, status_code, data):
        encoded = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_OPTIONS(self):
        self._write_json(204, {})

    def do_GET(self):
        if self.path == "/api/health":
            self._write_json(200, {"status": "ok"})
        else:
            self._write_json(404, {"error": "Endpoint not found"})

    def do_POST(self):
        if self.path == "/api/feedback":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)
            code, payload = handle_feedback_submission(body)
            self._write_json(code, payload)
        else:
            self._write_json(404, {"error": "Endpoint not found"})

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    init_db()
    server = HTTPServer(("127.0.0.1", 5000), FeedbackAPIHandler)
    print("Server running on http://127.0.0.1:5000")
    server.serve_forever()
