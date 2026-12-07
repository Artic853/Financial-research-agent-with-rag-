import io
import json
import unittest
from unittest.mock import patch
from research import ask


class ClientTests(unittest.TestCase):
    @patch("research.urlopen")
    def test_query(self, fetch):
        body = {"answer": "excerpt", "citations": [], "grounded": False}
        fetch.return_value = io.BytesIO(json.dumps(body).encode())
        self.assertEqual(ask("  ACME  "), body)
        req = fetch.call_args.args[0]
        self.assertEqual(json.loads(req.data), {"question": "ACME"})
        self.assertEqual(req.get_method(), "POST")

    @patch("research.urlopen")
    def test_input(self, fetch):
        for q in ["   ", "x" * 2001]:
            with self.assertRaises(ValueError):
                ask(q)
        fetch.assert_not_called()

    @patch("research.urlopen")
    def test_malformed_response(self, fetch):
        fetch.return_value = io.BytesIO(b'{"answer": "missing sources"}')
        with self.assertRaises(ValueError):
            ask("ACME")
