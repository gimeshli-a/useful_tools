import sys
import json
import os

DEFAULT_FORMAT = 'txt'  # Supported formats: 'txt', 'html', 'json'
DEFAULT_FILENAME = 'sample_file'
DEFAULT_CONTENT = "Sample content for testing purposes."

def generate_txt(filename):
    """Generates a plain text file."""
    with open(filename, 'w') as f:
        f.write(DEFAULT_CONTENT)
    print(f"[+] TXT file {filename} created.")

def generate_html(filename):
    """Generates a simple HTML file."""
    content = f"<html><body><h1>{DEFAULT_CONTENT}</h1></body></html>"
    with open(filename, 'w') as f:
        f.write(content)
    print(f"[+] HTML file {filename} created.")

def generate_json(filename):
    """Generates a simple JSON file."""
    data = {"message": DEFAULT_CONTENT}
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"[+] JSON file {filename} created.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        fmt = sys.argv[1].lower()
    else:
        fmt = DEFAULT_FORMAT

    filename = f"{DEFAULT_FILENAME}.{fmt}"

    if fmt == 'txt':
        generate_txt(filename)
    elif fmt == 'html':
        generate_html(filename)
    elif fmt == 'json':
        generate_json(filename)
    else:
        print(f"Error: unsupported format '{fmt}'. Use txt, html, or json.")
