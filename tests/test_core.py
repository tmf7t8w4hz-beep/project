import unittest

from wordcounter.core import count_text


class CountTextTests(unittest.TestCase):
    def test_empty_text(self) -> None:
        self.assertEqual(count_text(""), {"lines": 0, "words": 0, "characters": 0})

    def test_counts_words_lines_and_characters(self) -> None:
        text = "Hello world!\nA second line."
        counts = count_text(text)

        self.assertEqual(counts["lines"], 2)
        self.assertEqual(counts["words"], 6)
        self.assertEqual(counts["characters"], len(text))


if __name__ == "__main":
    unittest.main()
