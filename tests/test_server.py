import unittest

from app.server import route


class RouteTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(route("/health"), (200, {"status": "ok"}))

    def test_version(self):
        status, body = route("/version")
        self.assertEqual(status, 200)
        self.assertIn("version", body)

    def test_unknown_path(self):
        self.assertEqual(route("/nope")[0], 404)


if __name__ == "__main__":
    unittest.main()
