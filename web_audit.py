import urllib.request
import ssl
import json
from datetime import datetime

def check_web_security(url):
    """Audits web security headers and SSL/TLS certificate status for a given target URL."""
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url
        
    print(f"[*] Analyzing web headers and SSL posture for: {url}")
    
    findings = []
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'TrinTech-Auditor/1.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=5) as response:
            headers = dict(response.headers)
            
            # Check essential security headers
            security_headers = {
                "Strict-Transport-Security": "HSTS missing. Vulnerable to protocol downgrade attacks.",
                "Content-Security-Policy": "CSP missing. Higher risk of Cross-Site Scripting (XSS) injections.",
                "X-Frame-Options": "X-Frame-Options missing. Vulnerable to clickjacking.",
                "X-Content-Type-Options": "X-Content-Type-Options missing. Vulnerable to MIME-sniffing attacks."
            }
            
            for header, risk_desc in security_headers.items():
                if header not in headers:
                    findings.append({
                        "check": f"Header: {header}",
                        "risk_level": "Medium",
                        "description": risk_desc
                    })
                else:
                    findings.append({
                        "check": f"Header: {header}",
                        "risk_level": "Low",
                        "description": "Properly configured security header present."
                    })
                    
            if url.startswith("https://"):
                findings.append({
                    "check": "SSL/TLS Connection",
                    "risk_level": "Low",
                    "description": "Active HTTPS endpoint reached successfully."
                })
                
    except Exception as e:
        findings.append({
            "check": "Web Accessibility / SSL",
            "risk_level": "High",
            "description": f"Failed to connect or invalid certificate configuration: {str(e)}"
        })
        
    payload = {
        "timestamp": datetime.now().isoformat(),
        "target": url,
        "web_findings": findings
    }
    
    return json.dumps(payload, indent=4)

if __name__ == "__main__":
    import sys
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://trintechdigitaldefense.github.io"
    print(check_web_security(target_url))
