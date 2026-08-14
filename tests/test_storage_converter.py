import unittest

from storage_converter import bytes_to_kib


class TestBytesToKib(unittest.TestCase):
    """Tests for bytes_to_kib() function."""

    def test_2048_bytes_returns_2_kib(self):
        actual = bytes_to_kib(2048)
        expected = 2.0

        self.assertEqual(actual, expected)
