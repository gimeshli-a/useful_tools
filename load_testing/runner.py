import logging
import os
import socket
import subprocess
import sys
import time
import webbrowser
import atexit

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def is_port_free(port):
    """Checks if the specified port is free on localhost."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(("0.0.0.0", port))
            return True
        except OSError:
            return False


def kill_port_process(port, retries=3, delay=2):
    """Terminates the process using the specified port, with retries."""
    try:
        result = subprocess.run(
            ["lsof", "-t", f"-i:{port}"],
            capture_output=True,
            text=True
        )

        if result.stdout:
            pids = result.stdout.strip().split('\n')
            logger.info(f"Found {len(pids)} processes using port {port}. Terminating them...")

            for pid in pids:
                logger.info(f"Terminating process with PID {pid}...")
                for attempt in range(retries):
                    try:
                        subprocess.run(["kill", "-9", pid], check=True)
                        logger.info(f"Process with PID {pid} has been terminated.")
                        break
                    except subprocess.CalledProcessError as e:
                        logger.error(f"Attempt to terminate process with PID {pid} failed: {e}")
                        if attempt < retries - 1:
                            logger.info(f"Retrying in {delay} seconds...")
                            time.sleep(delay)
                        else:
                            logger.error(f"Failed to terminate process with PID {pid} after {retries} attempts.")
        else:
            logger.info(f"Port {port} is free.")
    except Exception as e:
        logger.error(f"Could not terminate process on port {port}: {e}")


def run_locust():
    """Configures and runs Locust with parameters from environment variables or defaults."""
    # Load settings from environment variables or use defaults
    host = os.getenv("LOCUST_HOST", "https://example.com")
    users = os.getenv("LOCUST_USERS", "100")
    spawn_rate = os.getenv("LOCUST_SPAWN_RATE", "20") # More realistic spawn rate
    web_port = int(os.getenv("LOCUST_PORT", "8089"))

    if not is_port_free(web_port):
        logger.warning(f"Port {web_port} is occupied! Attempting to free it...")
        kill_port_process(web_port)

        time.sleep(3)

    if not is_port_free(web_port):
        logger.error(f"Port {web_port} is still occupied! Terminating.")
        sys.exit(1)

    locust_cmd = [
        sys.executable,
        "-m", "locust",
        "-f", "locustfile.py",
        "--host", host,
        "--users", str(users),
        "--spawn-rate", str(spawn_rate),
        "--web-host", "0.0.0.0",
        "--web-port", str(web_port),
    ]

    logger.info(f"Starting Locust with command: {' '.join(locust_cmd)}")

    try:
        atexit.register(lambda: kill_port_process(web_port))

        with subprocess.Popen(
                locust_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
        ) as process:

            time.sleep(5)

            if process.poll() is not None:
                logger.error("Locust terminated with an error.")
                stdout_output = process.stdout.read()
                stderr_output = process.stderr.read()

                if stdout_output:
                    logger.error(f"STDOUT:\n{stdout_output}")
                if stderr_output:
                    logger.error(f"STDERR:\n{stderr_output}")
                else:
                    logger.error("STDERR is empty - the error might have occurred before execution started.")

                sys.exit(1)

            logger.info("Opening http://localhost:8089 in the browser...")
            webbrowser.open("http://localhost:8089")

            for line in process.stdout:
                print(line.strip())

            return_code = process.wait()
            if return_code != 0:
                logger.error(f"Locust terminated with code {return_code}")
                stderr_output = process.stderr.read()
                if stderr_output:
                    logger.error(f"STDERR:\n{stderr_output}")
                sys.exit(return_code)

    except Exception as e:
        logger.error(f"Error starting Locust: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    run_locust()