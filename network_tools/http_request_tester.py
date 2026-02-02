import sys
import requests
import json

DEFAULT_METHOD = 'get'
DEFAULT_URL = 'https://www.example.com'
DEFAULT_TIMEOUT = 10

def http_request(method, url, data=None, headers=None, timeout=DEFAULT_TIMEOUT):
    """
    Sends an HTTP request and prints the response details.

    Args:
        method (str): HTTP method (GET, POST, etc.).
        url (str): Target URL.
        data (dict/str, optional): Request payload.
        headers (dict, optional): Request headers.
        timeout (int): Request timeout in seconds.
    """
    method = method.upper()
    try:
        response = requests.request(
            method=method,
            url=url,
            data=data,
            headers=headers,
            timeout=timeout
        )
        
        print(f"[{method}] {url}")
        print(f"Status: {response.status_code} {response.reason}")
        print(f"Headers: {json.dumps(dict(response.headers), indent=2, ensure_ascii=False)}")
        print("-" * 20)
        
        try:
            # Try to print as pretty JSON
            print(json.dumps(response.json(), indent=2, ensure_ascii=False))
        except ValueError:
            # If not JSON, print as text
            print(response.text[:1000])
            if len(response.text) > 1000:
                print("... [output truncated]")
                
    except requests.RequestException as e:
        print(f"HTTP Request error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2 and not DEFAULT_URL:
        print("Usage: python http_request_tester.py <method> <url> [json_data] [headers]")
        sys.exit(1)
        
    method = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_METHOD
    url = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_URL
    
    data = None
    if len(sys.argv) > 3:
        try:
            data = json.loads(sys.argv[3])
        except json.JSONDecodeError:
            data = sys.argv[3]
            
    headers = None
    if len(sys.argv) > 4:
        try:
            headers = json.loads(sys.argv[4])
        except json.JSONDecodeError:
            print("Error: headers must be in JSON format")
            
    http_request(method, url, data=data, headers=headers)
