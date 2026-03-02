# Lightweight Vulnerability Scanner (Python)

A modular automated web security scanning tool built using Python.

## Features
- Open port scanning
- HTTP security header analysis
- Insecure cookie detection
- Basic OWASP Top 10 misconfiguration checks
- Structured HTML report generation

## Tech Stack
- Python 3
- requests
- BeautifulSoup
- socket

## How to Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py