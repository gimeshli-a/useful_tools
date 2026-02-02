# Data Generators
[English](README.md) | [Русский](README_ru.md)

This directory contains tools for generating test user data in various formats (CSV, JSON, XML).

## Tools

### 1. CSV Generation
**File:** `generate_users_csv.py`  
Generates a list of random users (Name, Phone, Email) in CSV format.

**Usage:**
```bash
python data_generators/generate_users_csv.py [count] [file_path]
```
Example:
```bash
python data_generators/generate_users_csv.py 100 data/users.csv
```

### 2. JSON Generation
**File:** `generate_users_json.py`  
Generates a list of random users in JSON format.

**Usage:**
```bash
python data_generators/generate_users_json.py [count]
```
Example:
```bash
python data_generators/generate_users_json.py 50
```

### 3. XML Generation
**File:** `generate_users_xml.py`  
Generates a list of random users in XML format.

**Usage:**
```bash
python data_generators/generate_users_xml.py [count]
```
Example:
```bash
python data_generators/generate_users_xml.py 50
```

## Dependencies
Scripts require the `Faker` library.

Installation:
```bash
pip install Faker
```
