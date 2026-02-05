# Quick Start Guide

## Running the Streamlit Demo

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `pytest` and `pytest-cov` for testing
- `streamlit` for the web interface

### Step 2: Launch the Streamlit App

```bash
streamlit run app.py
```

The app will automatically open in your default web browser at `http://localhost:8501`

### Step 3: Explore the Interface

The Streamlit interface includes:

#### 🏠 Home Page
- Overview of all utilities
- Quick demo sections

#### 📁 File Utilities
- **Read File**: Upload or specify a file path to read
- **Write File**: Write content to a file with automatic directory creation
- **File Size**: Get the size of any file

#### 📊 Data Utilities
- **Flatten List**: Convert nested lists to flat lists
- **Chunk List**: Split lists into chunks of specified size
- **Merge Dicts**: Merge multiple dictionaries

#### 📝 String Utilities
- **Slugify**: Convert strings to URL-friendly slugs
- **Truncate**: Truncate strings with custom suffix
- **Normalize Whitespace**: Clean up whitespace in strings

#### ✅ Validation Utilities
- **Email Validation**: Validate single or multiple email addresses
- **URL Validation**: Validate single or multiple URLs
- **Filename Validation**: Check if filenames are valid (including Windows reserved names)

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html
```

## Running the Example Script

```bash
python example.py
```

This will demonstrate all utility functions via command-line output.

## Troubleshooting

### Streamlit not found
If you get an error that Streamlit is not found:
```bash
pip install streamlit
```

### Port already in use
If port 8501 is already in use, Streamlit will automatically use the next available port.

### Import errors
Make sure you're running commands from the project root directory where `src/` and `app.py` are located.

