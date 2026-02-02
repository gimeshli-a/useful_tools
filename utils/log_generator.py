import sys
import random
import time
from datetime import datetime

DEFAULT_LOG_LINES = 100
DEFAULT_LOG_FILE = "app.log"

LEVELS = ['INFO', 'WARNING', 'ERROR', 'DEBUG']

def generate_logs(num_lines, filename):
    """
    Generates a specified number of fake log lines and writes them to a file.

    Args:
        num_lines (int): Number of log lines to generate.
        filename (str): Name of the output file.
    """
    with open(filename, 'w') as f:
        for _ in range(num_lines):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            level = random.choice(LEVELS)
            message = f"Sample log message with level {level}"
            f.write(f"{timestamp} [{level}] {message}\n")
    print(f"[+] Logs generated to file: {filename}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            num_lines = int(sys.argv[1])
        except ValueError:
            num_lines = DEFAULT_LOG_LINES
    else:
        num_lines = DEFAULT_LOG_LINES
    generate_logs(num_lines, DEFAULT_LOG_FILE)
