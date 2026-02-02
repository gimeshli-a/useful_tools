# Database Tools
[English](README.md) | [Русский](README_ru.md)

This directory contains tools for interacting with databases, checking connections, and verifying data.

## Tools

### 1. DB Connector Check
**File:** `db_connector_check.py`  
A utility to verify connectivity to a SQLite database and execute a test query.

**Usage:**
```bash
python db_tools/db_connector_check.py path/to/database.db "SELECT * FROM table LIMIT 5"
```

## Dependencies
Uses the built-in `sqlite3` library.
