"""
Example usage of Project Lab utilities.
"""

from src import (
    read_file_safe,
    write_file_safe,
    get_file_size,
    flatten_list,
    chunk_list,
    merge_dicts,
    slugify,
    truncate,
    normalize_whitespace,
    is_email,
    is_url,
    is_valid_filename,
)


def main():
    """Demonstrate usage of various utility functions."""
    
    print("=" * 60)
    print("Project Lab - Utility Functions Demo")
    print("=" * 60)
    
    # File utilities
    print("\n1. File Utilities:")
    print("-" * 60)
    test_file = "example_output.txt"
    write_file_safe(test_file, "Hello, World!\nThis is a test file.")
    print(f"[OK] Written to {test_file}")
    
    content = read_file_safe(test_file)
    if content:
        print(f"[OK] Read from {test_file}: {content[:30]}...")
    
    file_size = get_file_size(test_file)
    print(f"[OK] File size: {file_size} bytes")
    
    # Data utilities
    print("\n2. Data Utilities:")
    print("-" * 60)
    nested = [1, [2, 3], [4, [5, 6]]]
    flat = flatten_list(nested)
    print(f"[OK] Flattened {nested} -> {flat}")
    
    numbers = list(range(1, 11))
    chunks = list(chunk_list(numbers, 3))
    print(f"[OK] Chunked {numbers} -> {chunks}")
    
    dict1 = {"a": 1, "b": 2}
    dict2 = {"b": 3, "c": 4}
    merged = merge_dicts(dict1, dict2)
    print(f"[OK] Merged {dict1} and {dict2} -> {merged}")
    
    # String utilities
    print("\n3. String Utilities:")
    print("-" * 60)
    text = "Hello World!"
    slug = slugify(text)
    print(f"[OK] Slugified '{text}' -> '{slug}'")
    
    long_text = "This is a very long string that needs truncation"
    truncated = truncate(long_text, 30)
    print(f"[OK] Truncated '{long_text}' -> '{truncated}'")
    
    messy = "Hello    World\t\twith   spaces"
    normalized = normalize_whitespace(messy)
    print(f"[OK] Normalized '{messy}' -> '{normalized}'")
    
    # Validation utilities
    print("\n4. Validation Utilities:")
    print("-" * 60)
    emails = ["user@example.com", "invalid-email", "test@domain.co.uk"]
    for email in emails:
        valid = is_email(email)
        print(f"[OK] Email '{email}': {valid}")
    
    urls = ["https://example.com", "not-a-url", "http://test.com/path"]
    for url in urls:
        valid = is_url(url)
        print(f"[OK] URL '{url}': {valid}")
    
    filenames = ["my_file.txt", "file<>name", "CON.txt", "valid-name_123.py"]
    for filename in filenames:
        valid = is_valid_filename(filename)
        print(f"[OK] Filename '{filename}': {valid}")
    
    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

