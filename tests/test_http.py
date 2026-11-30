import contextlib
import io
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from spectre.cli import main
from spectre.http import collect
from spectre.scope import validate_target


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "http://example.invalid/")
        elif self.path == "/missing":
            self.send_response(404)
        else:
            self.send_response(200)
        self.send_header("X-Lab", "spectre")
        self.send_header("X-Lab", "duplicate")
        self.end_headers()

    def log_message(self, *args):
        pass


class ScopeTests(unittest.TestCase):
    def test_accepts_loopback(self):
        for url in ("http://127.0.0.1:8080/", "http://[::1]/"):
            self.assertEqual(validate_target(url), url)

    def test_rejects_outside_scope(self):
        for url in ("http://example.com/", "http://192.168.1.1/", "https://127.0.0.1/", "http://localhost/", "http://user@127.0.0.1/", "http://127.0.0.1:0/", "http://127.0.0.1/#x", "http://127.0.0.1/\n"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                validate_target(url)


class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_real_response(self):
        result = collect(self.base)
        self.assertEqual(result["status"], 200)
        self.assertEqual([h["value"] for h in result["headers"] if h["name"] == "x-lab"], ["spectre", "duplicate"])

    def test_http_error_is_evidence(self):
        self.assertEqual(collect(self.base + "/missing")["status"], 404)

    def test_redirect_not_followed(self):
        self.assertEqual(collect(self.base + "/redirect")["status"], 302)

    def test_cli_json(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main([self.base]), 0)
        self.assertEqual(json.loads(output.getvalue())["status"], 200)
