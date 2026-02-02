# Network Tools
[English](README.md) | [Русский](README_ru.md)

A set of network utilities for checking host availability, measuring response times, and testing HTTP requests.

## Tools

### 1. HTTP Request Tester
**File:** `http_request_tester.py`  
A universal tool for sending HTTP requests (GET, POST, PUT, DELETE, etc.) with support for custom headers and JSON data.

**Usage:**
```bash
python network_tools/http_request_tester.py [method] [url] [json_data] [json_headers]
```
Example:
```bash
python network_tools/http_request_tester.py post https://httpbin.org/post '{"key": "value"}' '{"Content-Type": "application/json"}'
```

### 2. Response Time Tracker
**File:** `response_time_tracker.py`  
Measures the time taken to receive a response from a specified URL.

**Usage:**
```bash
python network_tools/response_time_tracker.py [url]
```
Example:
```bash
python network_tools/response_time_tracker.py https://example.com
```

### 3. Ping Tool
**File:** `ping_tool.py`  
A simple utility for checking host availability via ICMP (ping). Works on Windows, Linux, and macOS.

**Usage:**
```bash
python network_tools/ping_tool.py [host]
```
Example:
```bash
python network_tools/ping_tool.py 8.8.8.8
```

### 4. Allure Report Processor
**File:** `allure_report.py`  
Processes raw Allure results (JSON files in the `allure-results` folder) and generates a text report `report.txt`.

**Usage:**
```bash
python network_tools/allure_report.py
```
*(Requires `allure-results` folder)*

## Dependencies
Most tools require the `requests` library.
```bash
pip install requests
```
