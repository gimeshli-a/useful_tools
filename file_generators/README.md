# File Generators
[English](README.md) | [Русский](README_ru.md)

This directory contains tools for generating files of a specified size and various formats for testing uploads or file processing.

## Tools

### 1. Generation by Size
**File:** `generate_file_by_size.py`  
Creates a binary file of the specified size (in megabytes) filled with random bytes.

**Usage:**
```bash
python file_generators/generate_file_by_size.py [size_in_MB]
```
Example:
```bash
python file_generators/generate_file_by_size.py 10
```
*(Default: creates `file_by_size.bin` of 1 MB)*

### 2. Various Formats
**File:** `generate_various_formats.py`  
Creates simple text, HTML, or JSON files with test content.

**Usage:**
```bash
python file_generators/generate_various_formats.py [format]
```
Available formats: `txt`, `html`, `json`.

Example:
```bash
python file_generators/generate_various_formats.py html
```
*(Default: creates `sample_file.txt`)*
