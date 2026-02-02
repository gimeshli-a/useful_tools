# Utils
[English](README.md) | [Русский](README_ru.md)

A set of general-purpose utility scripts.

## Tools

### 1. File Comparison
**File:** `compare_files.py`  
Compares two text files line by line and outputs the numbers of differing lines.

**Usage:**
```bash
python utils/compare_files.py [file_path1] [file_path2]
```
Example:
```bash
python utils/compare_files.py file1.txt file2.txt
```

### 2. Log Generator
**File:** `log_generator.py`  
Generates a file with fake logs (timestamp, log level, message).

**Usage:**
```bash
python utils/log_generator.py [line_count]
```
Example:
```bash
python utils/log_generator.py 200
```
*(Result is saved to `app.log`)*

### 3. Random Delay
**File:** `random_delay.py`  
Pauses execution for a random period of time. Useful for simulating real user behavior in scripts.

**Usage:**
```bash
python utils/random_delay.py
```
*(Default delay is between 1 and 5 seconds)*
