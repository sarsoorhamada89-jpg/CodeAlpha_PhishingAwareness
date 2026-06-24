import urllib.parse

def check_phishing(url):
    print(f"\n[!] Analyzing URL: {url}")
    legitimate_domains = ["paypal.com", "facebook.com", "google.com", "netflix.com", "amazon.com"]
    
    try:
        parsed_url = urllib.parse.urlparse(url)
        domain = parsed_url.netloc if parsed_url.netloc else parsed_url.path
        domain = domain.lower()
    except Exception:
        return "[-] Invalid URL format."

    is_suspicious = False

    if not url.startswith("https://"):
        print("[!] Warning: URL does not use HTTPS encryption.")
        is_suspicious = True

    for legit in legitimate_domains:
        if legit.split('.')[0] in domain and domain != legit and not domain.endswith("." + legit):
            print(f"[X] Alert: Potential Typosquatting detected! Imitation of '{legit}'.")
            is_suspicious = True

    phishing_keywords = ["login", "verify", "secure", "update", "banking", "free", "gift"]
    for keyword in phishing_keywords:
        if keyword in url.lower():
            print(f"[!] Warning: URL contains a phishing keyword: '{keyword}'.")
            is_suspicious = True

    if is_suspicious:
        return "[STATUS] ❌ High Risk: This URL shows phishing characteristics!"
    else:
        return "[STATUS] ✅ Low Risk: URL seems clear based on basic checks."

def main():
    print("=== CodeAlpha Phishing URL Detector ===")
    test_urls = [
        "https://www.paypal.com",
        "http://secure-login-paypal.com",
        "https://faceb00k.com/login",
        "http://my-netflix-update.net"
    ]
    for url in test_urls:
        result = check_phishing(url)
        print(result)
        print("-" * 40)

if name == "main":
    main()
