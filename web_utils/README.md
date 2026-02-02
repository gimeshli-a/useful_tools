# Web Utils
[English](README.md) | [Русский](README_ru.md)

Tools for checking and analyzing web pages.

## Tools

### 1. Broken Links Checker
**File:** `broken_links_checker.py`  
Scans a specified web page, finds all links (including relative ones), and checks their availability.

**Features:**
- Automatic conversion of relative links to absolute.
- Use of HEAD requests for faster checking.
- Error handling and output of a list of broken links with response codes.

**Usage:**
```bash
python web_utils/broken_links_checker.py [url]
```
Example:
```bash
python web_utils/broken_links_checker.py https://example.com
```

## Dependencies
Requires the `requests` library.
```bash
pip install requests
```
