import os
import sys

DEFAULT_FILE_SIZE_MB = 1  # File size in megabytes
DEFAULT_FILENAME = "file_by_size.bin"  # Name of the generated file

def generate_file(size_mb, filename):
    """
    Generates a file of a specific size with random bytes.

    Args:
        size_mb (int): File size in MB.
        filename (str): Name of the output file.
    """
    size_bytes = size_mb * 1024 * 1024
    with open(filename, 'wb') as f:
        f.write(os.urandom(size_bytes))
    print(f"[+] File {filename} with size {size_mb} MB created.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            size_mb = int(sys.argv[1])
        except ValueError:
            size_mb = DEFAULT_FILE_SIZE_MB
    else:
        size_mb = DEFAULT_FILE_SIZE_MB

    filename = DEFAULT_FILENAME
    generate_file(size_mb, filename)
