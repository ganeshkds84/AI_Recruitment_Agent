"""
Validation utility functions.
"""

import re
from pathlib import Path


def is_email(email: str) -> bool:
    """
    Validate if a string is a valid email address.
    
    Args:
        email: String to validate
        
    Returns:
        True if valid email, False otherwise
        
    Example:
        >>> is_email("user@example.com")
        True
        >>> is_email("invalid-email")
        False
    """
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_url(url: str) -> bool:
    """
    Validate if a string is a valid URL.
    
    Args:
        url: String to validate
        
    Returns:
        True if valid URL, False otherwise
        
    Example:
        >>> is_url("https://example.com")
        True
        >>> is_url("not-a-url")
        False
    """
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_filename(filename: str) -> bool:
    """
    Validate if a string is a valid filename.
    
    Args:
        filename: String to validate
        
    Returns:
        True if valid filename, False otherwise
        
    Example:
        >>> is_valid_filename("my_file.txt")
        True
        >>> is_valid_filename("file<>name")
        False
    """
    # Check for invalid characters
    invalid_chars = '<>:"/\\|?*'
    if any(char in filename for char in invalid_chars):
        return False
    
    # Check for reserved names (Windows)
    reserved_names = {
        "CON", "PRN", "AUX", "NUL",
        "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
        "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9"
    }
    name_without_ext = Path(filename).stem.upper()
    if name_without_ext in reserved_names:
        return False
    
    # Check if filename is not empty
    if not filename or filename.strip() == "":
        return False
    
    return True

