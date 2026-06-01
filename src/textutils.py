"""A small text-processing module used to demonstrate the CI/CD pipeline.

The point of this project is the AWS pipeline that builds, tests and packages
this code — not the code itself, which is intentionally simple.
"""
import re


def slugify(text: str) -> str:
    """Convert arbitrary text into a URL-friendly slug."""
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text)
    return text.strip("-")


def word_count(text: str) -> int:
    """Return the number of words in a string."""
    return len(text.split())


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length characters, adding a suffix if cut."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    return text[: max(0, max_length - len(suffix))] + suffix


def is_palindrome(text: str) -> bool:
    """Return True if the text is a palindrome, ignoring case and non-letters."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1] and len(cleaned) > 0
