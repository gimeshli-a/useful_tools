import sys
import requests
import re
from urllib.parse import urljoin, urlparse

DEFAULT_URL = "https://www.example.com"

def get_links_from_html(html, base_url):
    """
    Extracts all links from HTML, including relative ones.

    Args:
        html (str): HTML content.
        base_url (str): Base URL to resolve relative links.

    Returns:
        set: A set of absolute URLs.
    """
    # Regex to find href values
    pattern = re.compile(r'href=["\'](.[^"\']+)["\']', re.IGNORECASE)
    links = set()
    for match in pattern.finditer(html):
        link = match.group(1)
        # Convert relative links to absolute
        full_url = urljoin(base_url, link)
        # Filter for http/https schemes only
        if urlparse(full_url).scheme in ['http', 'https']:
            links.add(full_url)
    return links

def check_broken_links(url):
    """
    Scans a page for broken links.

    Args:
        url (str): The URL of the page to scan.
    """
    try:
        print(f"Scanning page: {url}")
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            print(f"Access error for {url}: status {response.status_code}")
            return

        links = get_links_from_html(response.text, url)
        print(f"Found unique links: {len(links)}")

        broken = []
        for i, link in enumerate(links, 1):
            try:
                # Use HEAD for speed, but retry with GET if 405 (Method Not Allowed) is returned
                r = requests.head(link, timeout=5, allow_redirects=True)
                if r.status_code == 405:
                    r = requests.get(link, timeout=5, stream=True)
                
                if r.status_code >= 400:
                    broken.append((link, r.status_code))
            except requests.RequestException as e:
                broken.append((link, str(e)))
            
            if i % 10 == 0:
                print(f"Checked {i} out of {len(links)}...")

        if broken:
            print("\nBroken links found:")
            for link, status in broken:
                print(f"❌ {link} - {status}")
        else:
            print("\nNo broken links found.")
            
    except requests.RequestException as e:
        print(f"Request error to main page: {e}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    check_broken_links(url)
