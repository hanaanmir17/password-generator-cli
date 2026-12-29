import contextlib
import io
import string
import unittest
from unittest import mock

import generate


class GenerateTests(unittest.TestCase):
    def test_password_has_every_requested_character_type(self):
        password = generate.generate_password(length=4)
        self.assertEqual(len(password), 4)
        for group in (string.ascii_lowercase, string.ascii_uppercase, string.digits):
            self.assertTrue(set(password) & set(group))

    def test_too_short_length_is_a_usage_error(self):
        errors = io.StringIO()
        with mock.patch("sys.argv", ["generate.py", "-l", "2"]), contextlib.redirect_stderr(errors):
            with self.assertRaises(SystemExit) as caught:
                generate.main()
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("length must be at least 4", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
