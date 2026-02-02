import json
from json_repair import repair_json
import jsbeautifier
from googletrans import Translator
from time import sleep


eng_file = '/Users/gimeshli.a/Desktop/IT_Project/QA Automation Python/useful/prohabit_postman_collection.json'
output_file = '/Users/gimeshli.a/Desktop/IT_Project/QA Automation Python/useful/Byte_Swagger_collection_RUS_fixed.json'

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

def translate_text(text, translator, src='en', dest='ru'):
    """
    Translates text using the provided translator.

    Args:
        text (str): Text to translate.
        translator: Translator object.
        src (str): Source language.
        dest (str): Destination language.

    Returns:
        str: Translated text or original if translation fails.
    """
    try:
        if not text or not isinstance(text, str):
            return text
        translated = translator.translate(text, src=src, dest=dest)
        return translated.text
    except Exception as e:
        print(f"⚠️ Translation error for text '{text}': {e}")
        return text

def translate_data(data, translator, path=""):
    """
    Recursively translates description, summary, tags, and title fields to Russian.

    Args:
        data (dict/list): Data to translate.
        translator: Translator object.
        path (str): Current path for logging.

    Returns:
        Translated data.
    """
    if isinstance(data, dict):
        result = data.copy()
        for key, value in data.items():
            current_path = f"{path}.{key}" if path else key
            if key in ["description", "summary", "title"] and isinstance(value, str):
                translated = translate_text(value, translator)
                print(f"📝 Translation for {current_path}: '{value}' → '{translated}'")
                result[key] = translated
                sleep(0.1)
            elif key == "tags" and isinstance(value, list):
                translated_tags = [translate_text(tag, translator) for tag in value if isinstance(tag, str)]
                print(f"📝 Translation for {current_path}: {value} → {translated_tags}")
                result[key] = translated_tags
                sleep(0.1)
            else:
                result[key] = translate_data(value, translator, current_path)
        return result
    elif isinstance(data, list):
        return [translate_data(item, translator, f"{path}[{i}]") for i, item in enumerate(data)]
    return data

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
        print(f"✔️ JSON is valid: {file_path}")
        return True
    except json.JSONDecodeError as e:
        print(f"❌ JSON is invalid: {e}")
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            line, col = e.lineno, e.colno
            print(f"Error on line {line}, column {col}:")
            start_line = max(0, line - 2)
            end_line = min(len(lines), line + 3)
            for i in range(start_line, end_line):
                prefix = ">>" if i == line - 1 else "  "
                print(f"{prefix}[{i+1}] {lines[i].strip()}")
                if i == line - 1:
                    print(" " * (col + len(f"{i+1}: ")) + "^")
        return False


translator = Translator()


eng_data = load_json_with_repair(eng_file)
if eng_data is None:
    print("❌ Failed to load English JSON. Aborting.")
    exit(1)


print("\n🚀 Starting translation to Russian...")
translated_data = translate_data(eng_data, translator)

opts = jsbeautifier.default_options()
opts.indent_size = 2
formatted_json = jsbeautifier.beautify(json.dumps(translated_data, ensure_ascii=False), opts)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(formatted_json)

print(f"✅ Done! Saved to: {output_file}")

validate_output_json(output_file)