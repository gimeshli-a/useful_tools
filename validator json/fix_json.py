import json
import os
from json_repair import repair_json
import jsbeautifier

# Replace absolute paths with relative ones or via env/args
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
eng_file = os.path.join(BASE_DIR, 'Byte_Swagger_collection_ENG.json')
rus_file = os.path.join(BASE_DIR, 'Byte_Swagger_collection_RUS.json')
output_file = os.path.join(BASE_DIR, 'Byte_Swagger_collection_RUS_fixed.json')

def load_json_with_repair(file_path):
    """
    Loads JSON from a file. If loading fails, attempts to repair it using json_repair.

    Args:
        file_path (str): Path to the JSON file.

    Returns:
        dict/list: Parsed JSON data or None if both loading and repair fail.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ JSON is invalid in file {file_path}: {e}")
        print("Attempting to repair JSON using json_repair...")
        with open(file_path, 'r', encoding='utf-8') as f:
            raw_content = f.read()
        try:
            repaired_json = repair_json(raw_content)
            return json.loads(repaired_json)
        except Exception as repair_error:
            print(f"❌ Failed to repair JSON: {repair_error}")
            return None

def find_fields(data, field_name, path="", fields=None):
    """
    Recursively searches for all occurrences of a specific field in the data.

    Args:
        data (dict/list): Data to search in.
        field_name (str): Name of the field to find.
        path (str): Current path for logging purposes.
        fields (list): List to accumulate findings.

    Returns:
        list: List of (path, value) tuples.
    """
    if fields is None:
        fields = []
    if isinstance(data, dict):
        for key, value in data.items():
            current_path = f"{path}.{key}" if path else key
            if key == field_name and isinstance(value, str):
                fields.append((current_path, value))
            else:
                find_fields(value, field_name, current_path, fields)
    elif isinstance(data, list):
        for i, item in enumerate(data):
            find_fields(item, field_name, f"{path}[{i}]", fields)
    return fields

def merge_translations(eng, rus, path=""):
    """
    Merges translations from the Russian JSON into the structure of the English JSON.

    Args:
        eng: Structure of the English JSON (source of truth for structure).
        rus: Structure of the Russian JSON (source of truth for translations).
        path (str): Current path for logging.

    Returns:
        Merged data.
    """
    if isinstance(eng, dict) and isinstance(rus, dict):
        result = eng.copy()
        for key in eng:
            current_path = f"{path}.{key}" if path else key
            if key in ["description", "title", "summary", "tags"]:
                if key in rus:
                    print(f"📝 Transferring translation for {current_path}: '{rus[key]}'")
                    result[key] = rus[key]
                elif key == "title" and "summary" in rus:
                    print(f"📝 Using summary for {current_path}: '{rus['summary']}'")
                    result[key] = rus["summary"]
            else:
                result[key] = merge_translations(eng[key], rus.get(key, {}), current_path)
        return result
    elif isinstance(eng, list) and isinstance(rus, list):
        if len(eng) != len(rus) and "tags" in path:
            print(f"📝 Transferring translation for {path}: '{rus}' (array length mismatch)")
            return rus if rus else eng
        return [merge_translations(e, r, f"{path}[{i}]") for i, (e, r) in enumerate(zip(eng, rus[:len(eng)]))]
    return eng

def validate_output_json(file_path):
    """
    Validates if the file contains a valid JSON.

    Args:
        file_path (str): Path to the file to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            json.load(f)
        print(f"✅ JSON is valid: {file_path}")
    except json.JSONDecodeError as e:
        print(f"❌ Created JSON is invalid: {e}")
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            line, col = e.lineno, e.colno
            print(f"Error on line {line}, column {col}:")
            start_line = max(0, line - 6)
            end_line = min(len(lines), line + 5)
            for i in range(start_line, end_line):
                prefix = ">>" if i == line - 1 else "  "
                print(f"{prefix} {i+1}: {lines[i].strip()}")
                if i == line - 1:
                    print(" " * (col + len(f"{i+1}: ")) + "^")
        return False
    return True


eng_data = load_json_with_repair(eng_file)
if eng_data is None:
    print("❌ Failed to load English JSON. Aborting.")
    exit(1)

rus_data = load_json_with_repair(rus_file)
if rus_data is None:
    print("❌ Failed to load or repair Russian JSON. Aborting.")
    exit(1)


print("📋 All 'title' fields in Russian JSON:")
rus_titles = find_fields(rus_data, "title")
for path, value in rus_titles:
    print(f"{path}: '{value}'")

print("📋 All 'summary' fields in Russian JSON:")
rus_summaries = find_fields(rus_data, "summary")
for path, value in rus_summaries:
    print(f"{path}: '{value}'")


merged_data = merge_translations(eng_data, rus_data)


opts = jsbeautifier.default_options()
opts.indent_size = 2
formatted_json = jsbeautifier.beautify(json.dumps(merged_data, ensure_ascii=False), opts)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(formatted_json)

print(f"✅ Done! Saved to: {output_file}")

validate_output_json(output_file)

print("📋 All 'title' fields in resulting JSON:")
merged_titles = find_fields(merged_data, "title")
for path, value in merged_titles:
    print(f"{path}: '{value}'")