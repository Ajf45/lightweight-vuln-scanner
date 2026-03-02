import os
from datetime import datetime
from scanner.utils import normalize_url, extract_hostname, safe_request
from scanner.port_scanner import scan_ports
from scanner.header_scanner import analyze_headers
from scanner.cookie_scanner import analyze_cookies
from scanner.owasp_scanner import test_sqli, test_xss

TEMPLATE_PATH = "templates/report_template.html"
REPORTS_DIR = "reports"

def generate_report(data):
    with open(TEMPLATE_PATH, "r") as f:
        template = f.read()

    for key, value in data.items():
        template = template.replace(f"{{{{ {key} }}}}", str(value))
    
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
    filepath = os.path.join(REPORTS_DIR, filename)

    with open(filepath, "w") as f:
        f.write(template)
    
    return filepath

def main():
    url = input("Enter target URL (e.g., http://example.com): ")
    url = normalize_url(url)
    hostname = extract_hostname(url)

    print("\n[+] Scanning ports...")
    ports = scan_ports(hostname)

    print("[+] Checking headers...")
    response = safe_request(url)
    missing_headers, _ = analyze_headers(response)

    print("[+] Checking cookies...")
    cookies = analyze_cookies(response)

    print("[+] Testing for OWASP Checks...")
    xss = test_xss(url)
    sqli = test_sqli(url)

    data = {
        "url": url,
        "ports": ports,
        "headers": missing_headers,
        "cookies": cookies,
        "owasp": f"XSS: {'Vulnerable' if xss else 'Not Vulnerable'}, SQLi: {'Vulnerable' if sqli else 'Not Vulnerable'}"
    }

    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR)
    
    report_path = generate_report(data)
    print(f"\nReport generated: {report_path}")

if __name__ == "__main__":
    main()