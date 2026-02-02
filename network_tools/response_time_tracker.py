import sys
import time
import requests

DEFAULT_URL = "https://www.google.com"

def measure_response_time(url):
    """
    Measures the response time of a GET request to the specified URL.

    Args:
        url (str): The URL to measure.
    """
    try:
        start = time.time()
        response = requests.get(url)
        elapsed = time.time() - start
        print(f"Status: {response.status_code}")
        print(f"Response time: {elapsed:.3f} seconds")
    except requests.RequestException as e:
        print(f"Request error: {e}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    measure_response_time(url)
