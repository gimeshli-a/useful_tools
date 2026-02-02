from flask import Flask, request, jsonify, send_file, make_response
from pyngrok import ngrok
import requests
import json
import logging
import whois
import ipaddress
import os
import sys

app = Flask(__name__)

logging.basicConfig(
    filename='logs.txt',
    level=logging.INFO,
    format='%(asctime)s\n%(message)s\n',
    encoding='utf-8'
)


@app.after_request
def add_ngrok_header(response):
    """
    Adds headers to bypass ngrok browser warning and disable caching.
    """
    response.headers['ngrok-skip-browser-warning'] = 'true'
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    print(f"Sent ngrok-skip-browser-warning header for response: {response.status}")
    return response


def get_ip_info(ip):
    """
    Fetches detailed information about an IP address using ip-api.com.

    Args:
        ip (str): IP address to lookup.

    Returns:
        dict: IP details or error message.
    """
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}?lang=en")
        response.raise_for_status()
        result = response.json()
        if result.get("status") == "fail":
            return {"error": f"Invalid IP address: {result.get('message')}"}

        is_private = ipaddress.ip_address(ip).is_private
        ip_type = "Private" if is_private else "Public"

        proxy = result.get("proxy", False)
        vpn = result.get("proxy", False)
        tor = result.get("proxy", False)
        malicious = "Unknown"
        reputation = "Unknown"

        device_type = "Unknown"
        device_os = "Unknown"
        user_agent = request.headers.get('User-Agent', '')
        if "Mobile" in user_agent:
            device_type = "Mobile Device"
        elif "Windows" in user_agent:
            device_os = "Windows"
            device_type = "PC"
        elif "Macintosh" in user_agent:
            device_os = "macOS"
            device_type = "PC"
        elif "Linux" in user_agent and "Android" not in user_agent:
            device_os = "Linux"
            device_type = "PC"
        elif "Android" in user_agent:
            device_os = "Android"
            device_type = "Mobile Device"
        elif "iPhone" in user_agent or "iPad" in user_agent:
            device_os = "iOS"
            device_type = "Mobile Device"

        return {
            "ip": ip,
            "ip_type": ip_type,
            "hostname": result.get("hostname", "Unknown"),
            "country": result.get("country", "Unknown"),
            "country_code": result.get("countryCode", "Unknown"),
            "region": result.get("regionName", "Unknown"),
            "city": result.get("city", "Unknown"),
            "zip": result.get("zip", "Unknown"),
            "latitude": result.get("lat", "Unknown"),
            "longitude": result.get("lon", "Unknown"),
            "timezone": result.get("timezone", "Unknown"),
            "isp": result.get("isp", "Unknown"),
            "org": result.get("org", "Unknown"),
            "as": result.get("as", "Unknown"),
            "mobile": result.get("mobile", False),
            "hosting": result.get("hosting", False),
            "proxy": proxy,
            "vpn": vpn,
            "tor": tor,
            "malicious": malicious,
            "reputation": reputation,
            "device_type": device_type,
            "device_os": device_os
        }
    except Exception as e:
        return {"error": f"Error during IP request: {str(e)}"}


def get_whois_info(ip):
    """
    Fetches WHOIS information for an IP address.

    Args:
        ip (str): IP address to lookup.

    Returns:
        dict: WHOIS details or error message.
    """
    try:
        w = whois.whois(ip)
        return {
            "domain": w.get("domain_name", "Unknown"),
            "registrar": w.get("registrar", "Unknown"),
            "whois_server": w.get("whois_server", "Unknown"),
            "updated_date": w.get("updated_date", "Unknown"),
            "creation_date": w.get("creation_date", "Unknown"),
            "expiration_date": w.get("expiration_date", "Unknown"),
            "name_servers": w.get("name_servers", "Unknown")
        }
    except Exception as e:
        return {"error": f"Error during WHOIS request: {str(e)}"}


def create_short_url(long_url):
    """
    Creates a shortened URL using the is.gd service.

    Args:
        long_url (str): The URL to shorten.

    Returns:
        str: Shortened URL or None if creation fails.
    """
    try:
        api_url = f"https://is.gd/create.php?format=json&url={requests.utils.quote(long_url)}"
        response = requests.get(api_url)
        print(f"Request to is.gd: URL={long_url}, Status={response.status_code}, Response={response.text}")
        if response.status_code == 200:
            try:
                data = response.json()
                short_url = data.get('shorturl')
                if short_url:
                    print(f"Short URL created: {short_url}")
                    logging.info(f"Short URL created: {short_url}")
                    return short_url
                else:
                    print(f"Error: 'shorturl' field missing in response: {data}")
                    logging.info(f"Error: 'shorturl' field missing in response: {data}")
                    return None
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON from is.gd: {str(e)}")
                print(f"Server response: {response.text}")
                logging.info(f"Error decoding JSON from is.gd: {str(e)}")
                return None
        else:
            print(f"is.gd API error: {response.status_code} - {response.text}")
            logging.info(f"is.gd API error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Error creating short URL: {str(e)}")
        logging.info(f"Error creating short URL: {str(e)}")
        return None


@app.route('/client-info')
def client_info():
    """Returns basic client information (IP and User-Agent)."""
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr).split(',')[0].strip()
    user_agent = request.headers.get('User-Agent', 'Unknown')
    return jsonify({
        "ip": client_ip,
        "userAgent": user_agent
    })


@app.route('/collect', methods=['POST'])
def collect_data():
    """
    Collects detailed data about the visitor, including IP info, WHOIS, and browser data.
    """
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr).split(',')[0].strip()
    ip_info = get_ip_info(client_ip)
    whois_info = get_whois_info(client_ip)

    data = request.get_json()
    log_message = (
        f"=== New Data Entry ===\n"
        f"Basic Info:\n"
        f"  IP Address: {client_ip}\n"
        f"  Hostname: {ip_info.get('hostname', 'Unknown')}\n"
        f"  Type: {ip_info.get('ip_type', 'Unknown')}\n"
        f"Geolocation:\n"
        f"  Country: {ip_info.get('country', 'Unknown')}\n"
        f"  Region: {ip_info.get('region', 'Unknown')}\n"
        f"  City: {ip_info.get('city', 'Unknown')}\n"
        f"  Latitude: {ip_info.get('latitude', 'Unknown')}\n"
        f"  Longitude: {ip_info.get('longitude', 'Unknown')}\n"
        f"  Timezone: {ip_info.get('timezone', 'Unknown')}\n"
        f"  Zip Code: {ip_info.get('zip', 'Unknown')}\n"
        f"Network Details:\n"
        f"  ISP: {ip_info.get('isp', 'Unknown')}\n"
        f"  AS: {ip_info.get('as', 'Unknown')}\n"
        f"  Org: {ip_info.get('org', 'Unknown')}\n"
        f"  Mobile: {ip_info.get('mobile', 'Unknown')}\n"
        f"  Hosting: {ip_info.get('hosting', 'Unknown')}\n"
        f"Security:\n"
        f"  Proxy: {ip_info.get('proxy', 'Unknown')}\n"
        f"  VPN: {ip_info.get('vpn', 'Unknown')}\n"
        f"  Tor: {ip_info.get('tor', 'Unknown')}\n"
        f"  Malicious: {ip_info.get('malicious', 'Unknown')}\n"
        f"  Reputation: {ip_info.get('reputation', 'Unknown')}\n"
        f"WHOIS Info:\n"
        f"  Domain: {whois_info.get('domain', 'Unknown')}\n"
        f"  Registrar: {whois_info.get('registrar', 'Unknown')}\n"
        f"  Updated: {whois_info.get('updated_date', 'Unknown')}\n"
        f"  Created: {whois_info.get('creation_date', 'Unknown')}\n"
        f"  Expires: {whois_info.get('expiration_date', 'Unknown')}\n"
        f"  Name Servers: {whois_info.get('name_servers', 'Unknown')}\n"
        f"Browser Info:\n"
        f"  Screen Resolution: {data.get('screen', 'Unknown')}\n"
        f"  Color Depth: {data.get('colorDepth', 'Unknown')}\n"
        f"  Language: {data.get('language', 'Unknown')}\n"
        f"  User-Agent: {data.get('userAgent', 'Unknown')}\n"
        f"  Cookies: {data.get('cookies', 'Unknown')}\n"
        f"  X-Forwarded-For: {request.headers.get('X-Forwarded-For', 'None')}\n"
        f"  Timezone: {data.get('timeZone', 'Unknown')}\n"
        f"  Platform: {data.get('platform', 'Unknown')}\n"
        f"  Memory: {data.get('deviceMemory', 'Unknown')}\n"
        f"  Cores: {data.get('hardwareConcurrency', 'Unknown')}\n"
        f"  Geolocation: {data.get('geolocation', 'Unknown')}\n"
        f"  Device Type: {ip_info.get('device_type', 'Unknown')}\n"
        f"  OS: {ip_info.get('device_os', 'Unknown')}\n"
        f"=========================="
    )

    logging.info(log_message)
    print(f"Data logged: IP={client_ip}, User-Agent={data.get('userAgent', 'Unknown')}")
    return jsonify({"status": "success"})


@app.route('/')
def serve_index():
    """Serves the main page (index.html)."""
    try:
        response = make_response(send_file('index.html'))
        response.headers['ngrok-skip-browser-warning'] = 'true'
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
        return response
    except FileNotFoundError:
        return jsonify({"error": "index.html not found"}), 404


@app.route('/favicon.ico')
def favicon():
    """Handles favicon request to avoid 404s."""
    response = make_response('', 204)
    response.headers['ngrok-skip-browser-warning'] = 'true'
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    return response


@app.route('/apple-touch-icon-precomposed.png')
@app.route('/apple-touch-icon.png')
def apple_touch_icon():
    """Handles Apple touch icon requests."""
    response = make_response('', 204)
    response.headers['ngrok-skip-browser-warning'] = 'true'
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    return response


if __name__ == "__main__":
    # ngrok authentication token
    auth_token = os.getenv("NGROK_AUTH_TOKEN")
    if not auth_token:
        print("Error: NGROK_AUTH_TOKEN environment variable is not set.")
        print("Please set it before running the app.")
        sys.exit(1)
        
    ngrok.set_auth_token(auth_token)
    public_url = ngrok.connect(5000, "http").public_url
    print(f"ngrok tunnel opened: {public_url}")

    short_url = create_short_url(public_url)
    if short_url:
        print(f"Short URL: {short_url}")
    else:
        print("Could not create short URL, use ngrok URL instead.")

    app.run(port=5000)