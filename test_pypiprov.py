import unittest
from pypiprov import classify


class T(unittest.TestCase):
    def test_classes(self):
        files = [{"filename": "a.whl", "provenance": "u"}, {"filename": "a.tar.gz"},
                 {"filename": "old.tar.gz", "provenance": "u"}]
        self.assertEqual(classify({"a.whl"}, files), "all")
        self.assertEqual(classify({"a.whl", "a.tar.gz"}, files), "some")
        self.assertEqual(classify({"a.tar.gz"}, files), "none")
        self.assertEqual(classify(set(), files), "no-files")


if __name__ == "__main__":
    unittest.main()
