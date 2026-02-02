"""Utility functions for text processing."""

import re


def slugify(text: str) -> str:
    """
    Convert text to URL-friendly slug.

    Args:
        text: The text to slugify

    Returns:
        A lowercase, hyphenated slug

    Example:
        >>> slugify("Hello World!")
        'hello-world'
        >>> slugify("  Multiple   Spaces  ")
        'multiple-spaces'
    """
    # Convert to lowercase
    slug = text.lower()

    # Replace spaces with hyphens
    slug = slug.replace(" ", "-")

    # Remove non-alphanumeric characters (except hyphens)
    slug = re.sub(r"[^a-z0-9-]", "", slug)

    # BUG: This doesn't handle multiple consecutive hyphens!
    # e.g., "Hello   World" becomes "hello---world" instead of "hello-world"

    return slug


def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to a maximum length.

    Args:
        text: The text to truncate
        max_length: Maximum length of the result
        suffix: String to append if truncated

    Returns:
        Truncated text with suffix if needed
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def word_count(text: str) -> int:
    """
    Count the number of words in text.

    Args:
        text: The text to count words in

    Returns:
        Number of words
    """
    return len(text.split())
