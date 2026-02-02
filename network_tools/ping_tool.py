import platform
import subprocess
import sys

DEFAULT_HOST = "8.8.8.8"  # Google DNS

def ping(host):
    """
    Pings a host and prints the output.
    Works on Windows, Linux, and macOS.
    """
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '4', host]

    try:
        output = subprocess.check_output(command, universal_newlines=True)
        print(output)
    except subprocess.CalledProcessError as e:
        print(f"Ping error: {e}")

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_HOST
    ping(host)
