"""
Tests for file utility functions.
"""

import pytest
import tempfile
import os
from src.file_utils import read_file_safe, write_file_safe, get_file_size


class TestReadFileSafe:
    def test_read_existing_file(self, temp_file):
        """Test reading an existing file."""
        content = read_file_safe(temp_file)
        assert content == "test content"
    
    def test_read_nonexistent_file(self):
        """Test reading a non-existent file."""
        content = read_file_safe("nonexistent_file_12345.txt")
        assert content is None
    
    def test_read_file_with_encoding(self, temp_dir):
        """Test reading file with specific encoding."""
        file_path = os.path.join(temp_dir, "test.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("test content")
        
        content = read_file_safe(file_path, encoding="utf-8")
        assert content == "test content"


class TestWriteFileSafe:
    def test_write_new_file(self, temp_dir):
        """Test writing to a new file."""
        file_path = os.path.join(temp_dir, "new_file.txt")
        result = write_file_safe(file_path, "new content")
        
        assert result is True
        assert os.path.exists(file_path)
        with open(file_path, "r") as f:
            assert f.read() == "new content"
    
    def test_write_overwrite_file(self, temp_file):
        """Test overwriting an existing file."""
        result = write_file_safe(temp_file, "overwritten content")
        
        assert result is True
        with open(temp_file, "r") as f:
            assert f.read() == "overwritten content"
    
    def test_write_creates_directories(self, temp_dir):
        """Test that write_file_safe creates parent directories."""
        file_path = os.path.join(temp_dir, "subdir", "nested", "file.txt")
        result = write_file_safe(file_path, "content")
        
        assert result is True
        assert os.path.exists(file_path)


class TestGetFileSize:
    def test_get_file_size_existing(self, temp_file):
        """Test getting size of existing file."""
        size = get_file_size(temp_file)
        assert size == len("test content")
    
    def test_get_file_size_nonexistent(self):
        """Test getting size of non-existent file."""
        size = get_file_size("nonexistent_file_12345.txt")
        assert size is None

