import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from textutils import slugify, word_count, truncate, is_palindrome  # noqa: E402


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_strips_punctuation(self):
        assert slugify("My Great Post!") == "my-great-post"

    def test_collapses_spaces(self):
        assert slugify("too    many   spaces") == "too-many-spaces"

    def test_trims_dashes(self):
        assert slugify("  --leading and trailing-- ") == "leading-and-trailing"


class TestWordCount:
    def test_counts_words(self):
        assert word_count("one two three") == 3

    def test_empty(self):
        assert word_count("") == 0

    def test_extra_whitespace(self):
        assert word_count("  spaced   out  ") == 2


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("short", 10) == "short"

    def test_truncates_with_suffix(self):
        assert truncate("abcdefghij", 5) == "ab..."

    def test_exact_length(self):
        assert truncate("12345", 5) == "12345"

    def test_negative_length_raises(self):
        with pytest.raises(ValueError):
            truncate("text", -1)


class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces_and_case(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_is_false(self):
        assert is_palindrome("") is False
