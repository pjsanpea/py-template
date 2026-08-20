import unittest

from app.main import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self) -> None:
        self.assertEqual(greet("world"), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
