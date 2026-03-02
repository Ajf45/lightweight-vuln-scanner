def analyze_cookies(response):
    insecure_cookies = []

    if not response:
        return insecure_cookies
    
    cookies = response.cookies

    for cookie in cookies:
        issues = []

        if not cookie.secure:
            issues.append("Missing Secure Flag")
        
        if not cookie.has_nonstandard_attr('HttpOnly'):
            issues.append("Missing HttpOnly Flag")

        if issues:
            insecure_cookies.append({
                'name': cookie.name,
                'issues': issues
            })
    
    return insecure_cookies
