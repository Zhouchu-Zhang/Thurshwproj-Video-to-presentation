import unittest
from recognizer import MockRecognizer
from slide import Slide

class TestRecognizer(unittest.TestCase):
    def setUp(self):
        self.recognizer = MockRecognizer()

    def test_recognize_returns_slide(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertIsInstance(result, Slide)

    def test_recognize_title_not_empty(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertTrue(len(result.title) > 0)

    def test_recognize_content_not_empty(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertTrue(len(result.content) > 0)

if __name__ == "__main__":
    unittest.main()