import requests

XSS_PAYLOADS = "<script>alert(1)</script>"
SQLI_PAYLOADS = "' OR '1'='1"

def test_xss(url):
    test_url = f"{url}?q={XSS_PAYLOADS}"
    try:
        r = requests.get(test_url, timeout=5)
        if XSS_PAYLOADS in r.text:
            return True
    except:
        pass
    return False

def test_sqli(url):
    test_url = f"{url}?id={SQLI_PAYLOADS}"
    try:
        r = requests.get(test_url, timeout=5)
        if "sql" in r.text.lower() or "syntax error" in r.text.lower():
            return True
    except:
        pass
    return False