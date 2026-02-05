"""
File utility functions for safe file operations.
"""

import os
from pathlib import Path
from typing import Optional


def read_file_safe(file_path: str, encoding: str = "utf-8") -> Optional[str]:
    """
    Safely read a file and return its contents.
    
    Args:
        file_path: Path to the file to read
        encoding: File encoding (default: utf-8)
        
    Returns:
        File contents as string, or None if file cannot be read
    """
    try:
        with open(file_path, "r", encoding=encoding) as f:
            return f.read()
    except (FileNotFoundError, PermissionError, IOError) as e:
        print(f"Error reading file {file_path}: {e}")
        return None


def write_file_safe(file_path: str, content: str, encoding: str = "utf-8") -> bool:
    """
    Safely write content to a file.
    
    Args:
        file_path: Path to the file to write
        content: Content to write to the file
        encoding: File encoding (default: utf-8)
        
    Returns:
        True if write was successful, False otherwise
    """
    try:
        # Create parent directories if they don't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, "w", encoding=encoding) as f:
            f.write(content)
        return True
    except (PermissionError, IOError) as e:
        print(f"Error writing file {file_path}: {e}")
        return False


def get_file_size(file_path: str) -> Optional[int]:
    """
    Get the size of a file in bytes.
    
    Args:
        file_path: Path to the file
        
    Returns:
        File size in bytes, or None if file doesn't exist
    """
    try:
        return os.path.getsize(file_path)
    except (FileNotFoundError, OSError):
        return None

