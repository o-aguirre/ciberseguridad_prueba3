import unittest
from hello import greetings

Class TestHello(unittest.TestCase):
    def test_hello(self):
        self.assertEqueal(
            greetings(),
            "Hello world"
        )

if __name__ == "__main__":
    unittest.main()
