# JSON Validator & Translator
[English](README.md) | [Русский](README_ru.md)

Tools for working with JSON files, including repairing broken structures and automatic field translation.

## Tools

### 1. Fix JSON
**File:** `fix_json.py`  
A script for recovering damaged JSON files and merging translations. It can:
- Automatically fix syntax errors in JSON (via `json_repair`).
- Transfer translations of specific fields (`title`, `description`, `summary`, `tags`) from one file to another.
- Format the resulting file (beautify).

**Usage:**
The script expects `Byte_Swagger_collection_ENG.json` and `Byte_Swagger_collection_RUS.json` to be in the same directory.
```bash
python "validator json/fix_json.py"
```

### 2. JSON Translation
**File:** `translation_json.py`  
Automatically translates text fields of a JSON file (e.g., Postman collections or Swagger) using Google Translate.

**Usage:**
Edit `eng_file` and `output_file` paths inside the script before running.
```bash
python "validator json/translation_json.py"
```

## Dependencies
Requires the following libraries:
```bash
pip install json-repair jsbeautifier googletrans==4.0.0-rc1
```
