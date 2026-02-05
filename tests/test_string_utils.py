"""
Tests for string utility functions.
"""

import pytest
from src.string_utils import slugify, truncate, normalize_whitespace


class TestSlugify:
    def test_slugify_simple(self):
        """Test slugifying a simple string."""
        result = slugify("Hello World")
        assert result == "hello-world"
    
    def test_slugify_with_special_chars(self):
        """Test slugifying a string with special characters."""
        result = slugify("Hello World!")
        assert result == "helloworld"
    
    def test_slugify_with_underscores(self):
        """Test slugifying a string with underscores."""
        result = slugify("hello_world")
        assert result == "hello-world"
    
    def test_slugify_custom_separator(self):
        """Test slugifying with custom separator."""
        result = slugify("Hello World", separator="_")
        assert result == "hello_world"
    
    def test_slugify_multiple_spaces(self):
        """Test slugifying with multiple spaces."""
        result = slugify("Hello    World")
        assert result == "hello-world"


class TestTruncate:
    def test_truncate_short_string(self):
        """Test truncating a string shorter than max length."""
        result = truncate("Hello", 10)
        assert result == "Hello"
    
    def test_truncate_long_string(self):
        """Test truncating a string longer than max length."""
        result = truncate("Hello World", 8)
        assert result == "Hello..."
    
    def test_truncate_custom_suffix(self):
        """Test truncating with custom suffix."""
        result = truncate("Hello World", 8, suffix="…")
        assert result == "Hello W…"
    
    def test_truncate_exact_length(self):
        """Test truncating a string at exact max length."""
        result = truncate("Hello", 5)
        assert result == "Hello"


class TestNormalizeWhitespace:
    def test_normalize_multiple_spaces(self):
        """Test normalizing multiple spaces."""
        result = normalize_whitespace("Hello    World")
        assert result == "Hello World"
    
    def test_normalize_tabs_and_spaces(self):
        """Test normalizing tabs and spaces."""
        result = normalize_whitespace("Hello\t\tWorld")
        assert result == "Hello World"
    
    def test_normalize_leading_trailing(self):
        """Test normalizing leading and trailing whitespace."""
        result = normalize_whitespace("  Hello World  ")
        assert result == "Hello World"
    
    def test_normalize_newlines(self):
        """Test normalizing newlines."""
        result = normalize_whitespace("Hello\n\nWorld")
        assert result == "Hello World"

