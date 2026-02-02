# Security Tools
[English](README.md) | [Русский](README_ru.md)

This directory contains tools for basic security testing and vulnerability scanning.

## Tools

### 1. XSS Fuzzer
**File:** `xss_fuzzer.py`  
Scans a URL for potential Cross-Site Scripting (XSS) vulnerabilities by injecting payloads into query parameters and checking if they are reflected in the response.

**Usage:**
```bash
python security_tools/xss_fuzzer.py "http://example.com/search?q=test"
```

## Dependencies
Requires the `requests` library.
```bash
pip install requests
```
