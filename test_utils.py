"""Tests for utility functions."""

import pytest
from utils import slugify, truncate, word_count


class TestSlugify:
    """Tests for the slugify function."""

    def test_basic_text(self):
        """Test basic text conversion."""
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        """Test removal of special characters."""
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        """Test handling of multiple spaces - THIS TEST FAILS due to bug."""
        # BUG: Multiple spaces should result in single hyphen
        assert slugify("Hello   World") == "hello-world"

    def test_leading_trailing_spaces(self):
        """Test trimming of spaces."""
        assert slugify("  Hello World  ") == "hello-world"

    def test_numbers(self):
        """Test that numbers are preserved."""
        assert slugify("Test 123") == "test-123"


class TestTruncate:
    """Tests for the truncate function."""

    def test_short_text(self):
        """Test that short text is not truncated."""
        assert truncate("Hello", 10) == "Hello"

    def test_long_text(self):
        """Test that long text is truncated with suffix."""
        assert truncate("Hello World", 8) == "Hello..."

    def test_custom_suffix(self):
        """Test custom suffix."""
        assert truncate("Hello World", 9, ">>") == "Hello W>>"


class TestWordCount:
    """Tests for the word_count function."""

    def test_basic_count(self):
        """Test basic word counting."""
        assert word_count("Hello World") == 2

    def test_multiple_spaces(self):
        """Test that multiple spaces don't affect count."""
        assert word_count("Hello   World") == 2

    def test_empty_string(self):
        """Test empty string returns appropriate count."""
        assert word_count("") == 1  # split() returns [''] for empty string
