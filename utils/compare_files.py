import sys

DEFAULT_FILE1 = 'file1.txt'
DEFAULT_FILE2 = 'file2.txt'

def compare_files(file1, file2):
    """
    Compares two files line by line and prints the differences.

    Args:
        file1 (str): Path to the first file.
        file2 (str): Path to the second file.
    """
    try:
        with open(file1, 'r') as f1, open(file2, 'r') as f2:
            content1 = f1.readlines()
            content2 = f2.readlines()

        differences = [i for i, (a, b) in enumerate(zip(content1, content2)) if a != b]

        if not differences and len(content1) == len(content2):
            print("Files are identical.")
        else:
            print(f"Files differ at lines: {', '.join(str(d+1) for d in differences)}")
            if len(content1) != len(content2):
                print("The number of lines in the files is different.")
    except FileNotFoundError as e:
        print(f"Error: file not found - {e}")

if __name__ == "__main__":
    file1 = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE1
    file2 = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_FILE2
    compare_files(file1, file2)
