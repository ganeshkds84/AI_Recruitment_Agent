"""
String manipulation utility functions.
"""

import re
from typing import Optional


def slugify(text: str, separator: str = "-") -> str:
    """
    Convert a string to a URL-friendly slug.
    
    Args:
        text: String to convert
        separator: Character to use as separator (default: "-")
        
    Returns:
        Slugified string
        
    Example:
        >>> slugify("Hello World!")
        "hello-world"
    """
    # Convert to lowercase
    text = text.lower()
    # Replace spaces and underscores with separator
    text = re.sub(r"[\s_]+", separator, text)
    # Remove all non-word characters except separator
    text = re.sub(r"[^\w" + re.escape(separator) + "]+", "", text)
    # Remove multiple consecutive separators
    text = re.sub(re.escape(separator) + "+", separator, text)
    # Remove leading/trailing separators
    text = text.strip(separator)
    return text


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """
    Truncate a string to a maximum length.
    
    Args:
        text: String to truncate
        max_length: Maximum length of the result
        suffix: Suffix to add if truncation occurs (default: "...")
        
    Returns:
        Truncated string
        
    Example:
        >>> truncate("Hello World", 8)
        "Hello..."
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def normalize_whitespace(text: str) -> str:
    """
    Normalize whitespace in a string (collapse multiple spaces to single space).
    
    Args:
        text: String to normalize
        
    Returns:
        String with normalized whitespace
        
    Example:
        >>> normalize_whitespace("Hello    World")
        "Hello World"
    """
    return re.sub(r"\s+", " ", text).strip()

