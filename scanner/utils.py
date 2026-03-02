import socket
from urllib.parse import urlparse

def normalize_url(url):
    if not url.startswith("http"):
        url = 'http://' + url
    return url

def extract_hostname(url):
    parsed_url = urlparse(url)
    return parsed_url.hostname

def safe_request(url, timeout=5):
    import requests
    try:
        response = requests.get(url, timeout=timeout)
        return response
    except requests.RequestException:
        return None