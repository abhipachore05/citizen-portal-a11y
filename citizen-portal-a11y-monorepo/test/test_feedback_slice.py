import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "server" / "src"))
from app import handle_feedback_submission, init_db


class FeedbackSliceTests(unittest.TestCase):
    def setUp(self):
        fd, self.db_file = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        init_db(self.db_file)

    def tearDown(self):
        if os.path.exists(self.db_file):
            os.remove(self.db_file)

    def test_rejects_blank_submission(self):
        code, data = handle_feedback_submission(b'{"title": "", "description": ""}', self.db_file)
        self.assertEqual(code, 400)
        self.assertIn("error", data)

    def test_saves_valid_issue(self):
        body = json.dumps({
            "title": "Dropdown menu not keyboard accessible",
            "category": "accessibility",
            "description": "Submenu opens only on hover."
        }).encode("utf-8")
        code, data = handle_feedback_submission(body, self.db_file)
        self.assertEqual(code, 201)
        self.assertEqual(data["title"], "Dropdown menu not keyboard accessible")

    def test_html_contains_accessibility_landmarks(self):
        html = (Path(__file__).resolve().parents[1] / "client" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="#main-content"', html)
        self.assertIn('<label for="title">', html)
        self.assertIn('aria-live="polite"', html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
