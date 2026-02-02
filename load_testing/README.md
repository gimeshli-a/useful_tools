# Load Testing
[English](README.md) | [Русский](README_ru.md)

Tools for conducting load testing of web applications using Locust.

## Tools

### 1. Load Scenario (Locustfile)
**File:** `locustfile.py`  
Contains user behavior descriptions: visiting the homepage, "About Us", services, contacts, and other random pages. Includes basic admin panel authentication and error handling.

### 2. Test Runner
**File:** `runner.py`  
A script for convenient Locust launching with automatic parameter configuration and port availability checks.

**Environment Variables:**
- `LOCUST_HOST`: Target URL for testing (default: `https://example.com`).
- `LOCUST_USERS`: Number of concurrent users (default: `100`).
- `LOCUST_SPAWN_RATE`: Rate at which new users are spawned (default: `20`).
- `LOCUST_PORT`: Port for Locust web interface (default: `8089`).

**Usage:**
```bash
python load_testing/runner.py
```
After launching, the script will automatically attempt to open the Locust web interface in your browser at `http://localhost:8089`.

## Dependencies
Requires the `locust` library.
```bash
pip install locust
```
