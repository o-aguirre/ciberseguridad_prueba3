import unittest
from hello import greetings

class TestHello(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(
            greetings(),
            "Hello world"
        )

if __name__ == "__main__":
    unittest.main()
