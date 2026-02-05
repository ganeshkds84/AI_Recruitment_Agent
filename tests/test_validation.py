"""
Tests for validation utility functions.
"""

import pytest
from src.validation import is_email, is_url, is_valid_filename


class TestIsEmail:
    def test_valid_email(self):
        """Test valid email addresses."""
        assert is_email("user@example.com") is True
        assert is_email("test.user@example.co.uk") is True
        assert is_email("user+tag@example.com") is True
    
    def test_invalid_email(self):
        """Test invalid email addresses."""
        assert is_email("invalid-email") is False
        assert is_email("@example.com") is False
        assert is_email("user@") is False
        assert is_email("user@example") is False
        assert is_email("") is False


class TestIsUrl:
    def test_valid_url(self):
        """Test valid URLs."""
        assert is_url("https://example.com") is True
        assert is_url("http://example.com") is True
        assert is_url("https://example.com/path") is True
        assert is_url("https://example.com/path?query=value") is True
    
    def test_invalid_url(self):
        """Test invalid URLs."""
        assert is_url("not-a-url") is False
        assert is_url("example.com") is False
        assert is_url("ftp://example.com") is False
        assert is_url("") is False


class TestIsValidFilename:
    def test_valid_filename(self):
        """Test valid filenames."""
        assert is_valid_filename("my_file.txt") is True
        assert is_valid_filename("file-name_123.py") is True
        assert is_valid_filename("file") is True
    
    def test_invalid_filename(self):
        """Test invalid filenames."""
        assert is_valid_filename("file<>name") is False
        assert is_valid_filename("file:name") is False
        assert is_valid_filename("file/name") is False
        assert is_valid_filename("file\\name") is False
        assert is_valid_filename("") is False
        assert is_valid_filename("   ") is False
    
    def test_reserved_names(self):
        """Test Windows reserved names."""
        assert is_valid_filename("CON.txt") is False
        assert is_valid_filename("PRN") is False
        assert is_valid_filename("COM1.txt") is False
        assert is_valid_filename("LPT1.txt") is False

