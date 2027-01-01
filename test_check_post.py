import unittest

from check_post import check

IMAGE = "Two rival cafes. One owner built both."


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class CheckPostTests(unittest.TestCase):
    def test_strong_sample_passes(self):
        self.assertEqual(check(read("sample/post_strong.txt"), IMAGE), [])

    def test_weak_sample_fails_on_four_rules(self):
        self.assertEqual(len(check(read("sample/post_weak.txt"), IMAGE)), 4)

    def test_em_dash_is_caught(self):
        self.assertIn("Contains an em dash.", check("5 shops \u2014 one owner"))


if __name__ == "__main__":
    unittest.main()
