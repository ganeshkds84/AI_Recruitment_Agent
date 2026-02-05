"""
Tests for data utility functions.
"""

import pytest
from src.data_utils import flatten_list, chunk_list, merge_dicts


class TestFlattenList:
    def test_flatten_simple_list(self):
        """Test flattening a simple list."""
        result = flatten_list([1, 2, 3])
        assert result == [1, 2, 3]
    
    def test_flatten_nested_list(self):
        """Test flattening a nested list."""
        result = flatten_list([1, [2, 3], [4, [5, 6]]])
        assert result == [1, 2, 3, 4, 5, 6]
    
    def test_flatten_empty_list(self):
        """Test flattening an empty list."""
        result = flatten_list([])
        assert result == []
    
    def test_flatten_deeply_nested(self):
        """Test flattening a deeply nested list."""
        result = flatten_list([1, [2, [3, [4, 5]]]])
        assert result == [1, 2, 3, 4, 5]


class TestChunkList:
    def test_chunk_list_even(self):
        """Test chunking a list with even division."""
        result = list(chunk_list([1, 2, 3, 4, 5, 6], 2))
        assert result == [[1, 2], [3, 4], [5, 6]]
    
    def test_chunk_list_uneven(self):
        """Test chunking a list with uneven division."""
        result = list(chunk_list([1, 2, 3, 4, 5], 2))
        assert result == [[1, 2], [3, 4], [5]]
    
    def test_chunk_list_single_chunk(self):
        """Test chunking a list into a single chunk."""
        result = list(chunk_list([1, 2, 3], 10))
        assert result == [[1, 2, 3]]
    
    def test_chunk_list_empty(self):
        """Test chunking an empty list."""
        result = list(chunk_list([], 2))
        assert result == []


class TestMergeDicts:
    def test_merge_two_dicts(self):
        """Test merging two dictionaries."""
        result = merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
        assert result == {"a": 1, "b": 3, "c": 4}
    
    def test_merge_multiple_dicts(self):
        """Test merging multiple dictionaries."""
        result = merge_dicts(
            {"a": 1},
            {"b": 2},
            {"c": 3, "a": 4}
        )
        assert result == {"a": 4, "b": 2, "c": 3}
    
    def test_merge_empty_dicts(self):
        """Test merging empty dictionaries."""
        result = merge_dicts({}, {})
        assert result == {}
    
    def test_merge_single_dict(self):
        """Test merging a single dictionary."""
        result = merge_dicts({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}

