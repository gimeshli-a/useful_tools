# Performance Tools
[English](README.md) | [Русский](README_ru.md)

This directory contains tools for monitoring system performance and resources during testing.

## Tools

### 1. Resource Monitor
**File:** `resource_monitor.py`  
Monitors CPU usage, memory usage, and available memory over a specified period.

**Usage:**
```bash
python performance_tools/resource_monitor.py [duration_seconds] [interval_seconds]
```
Example:
```bash
python performance_tools/resource_monitor.py 60 5
```

## Dependencies
Requires the `psutil` library.
```bash
pip install psutil
```
