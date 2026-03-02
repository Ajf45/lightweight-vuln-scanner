SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Referrer-Policy",
]

def analyze_headers(response):
    missing = []
    present = {}

    if not response:
        return [], {}
    
    headers = response.headers

    for header in SECURITY_HEADERS:
        if header not in headers:
            missing.append(header)
        else:
            present[header] = headers[header]
    
    return missing, present