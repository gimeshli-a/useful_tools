# Useful Tools
[English](README.md) | [Русский](README_ru.md)

A collection of Python scripts for various automation tasks.

---

## Project Structure

```text
useful/
│
├── data_generators/          # Test data generation (Name, Phone, Email)
│   ├── generate_users_csv.py # Generate CSV with users
│   ├── generate_users_json.py# Generate JSON with users
│   └── generate_users_xml.py # Generate XML with users
│
├── file_generators/          # File generation of specific size and format
│   ├── generate_file_by_size.py # Generate file of N MB
│   └── generate_various_formats.py # TXT, HTML, JSON generation
│
├── network_tools/            # Network utilities
│   ├── ping_tool.py          # Ping host
│   ├── response_time_tracker.py # Measure response time
│   ├── http_request_tester.py   # HTTP GET/POST requests
│   └── allure_report.py      # Allure report processor
│
├── web_utils/                # Web testing tools
│   └── broken_links_checker.py # Broken links scanner
│
├── security_tools/           # Security & Vulnerability tools
│   └── xss_fuzzer.py         # XSS vulnerability scanner
│
├── db_tools/                 # Database utilities
│   └── db_connector_check.py # SQLite connection checker
│
├── performance_tools/        # Resource monitoring
│   └── resource_monitor.py   # CPU & Memory tracker
│
├── ngrok/                    # Ngrok & Flask app
│   ├── app.py                # Data collection server
│   └── index.html            # Client page
│
├── utils/                    # Misc utilities
│   ├── random_delay.py       # Simulated user delay
│   ├── log_generator.py      # Fake log generation
│   └── compare_files.py      # Line-by-line file comparison
│
├── validator json/           # JSON tools
│   ├── fix_json.py           # Repair and merge JSON
│   └── translation_json.py   # JSON translation
│
└── README.md                 # Project documentation
```

---

## Usage Examples

### 1. Data Generation
```bash
# Generate CSV with 50 users
python data_generators/generate_users_csv.py 50 data/users.csv
```

### 2. Network Testing
```bash
# HTTP POST request with JSON
python network_tools/http_request_tester.py post https://httpbin.org/post '{"key": "value"}' '{"Content-Type": "application/json"}'

# Measure response time
python network_tools/response_time_tracker.py https://example.com
```

### 3. Web Utilities
```bash
# Scan for broken links
python web_utils/broken_links_checker.py https://example.com
```

### 4. Security & Performance
```bash
# Scan for XSS
python security_tools/xss_fuzzer.py "https://example.com/search?q=test"

# Monitor resources for 30 seconds
python performance_tools/resource_monitor.py 30 2
```

### 5. Miscellaneous
```bash
# Generate 200 log lines
python utils/log_generator.py 200

# Compare two files
python utils/compare_files.py file1.txt file2.txt
```