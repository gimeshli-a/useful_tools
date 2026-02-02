# Ngrok & Flask Application
[English](README.md) | [Русский](README_ru.md)

A Flask web application running through an ngrok tunnel. Designed to collect visitor information (IP, geolocation, browser data, WHOIS).

## Tools

### 1. Web Server
**File:** `app.py`  
Flask server that:
- Creates an ngrok tunnel on port 5000.
- Generates a short link via `is.gd`.
- Collects detailed IP information (via `ip-api.com`).
- Fetches WHOIS data.
- Logs all incoming data (screen, language, User-Agent, etc.).

### 2. Main Page
**File:** `index.html`  
The client-side part of the application that collects data via JavaScript and sends it to the `/collect` endpoint.

## Usage
Before running, set your ngrok authentication token as an environment variable:
```bash
export NGROK_AUTH_TOKEN="your_token_here"
python ngrok/app.py
```
Alternatively, you can create a `.env` file based on `.env.example`.

Upon launch, the console will display:
1. Direct ngrok link.
2. Short link (if creation succeeded).

## Dependencies
The application requires the following:
```bash
pip install flask pyngrok requests python-whois
```
*(Ngrok must also be installed and configured on the system)*
