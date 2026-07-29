import socket
import urllib.request
import json
import sys
from datetime import datetime

def perform_recon(target_domain):
    """Performs lightweight OSINT domain recon (IP resolution, DNS info, and HTTP headers)."""
    print(f"[*] Initiating OSINT reconnaissance for target: {target_domain}")
    
    clean_domain = target_domain.replace("https://", "").replace("http://", "").split("/")[0]
    
    recon_data = {
        "timestamp": datetime.now().isoformat(),
        "target": clean_domain,
        "ip_address": "N/A",
        "dns_records": [],
        "notes": []
    }
    
    try:
        ip = socket.gethostbyname(clean_domain)
        recon_data["ip_address"] = ip
        recon_data["dns_records"].append(f"A Record: {ip}")
        print(f"[+] Resolved IP Address: {ip}")
    except socket.gaierror as e:
        recon_data["notes"].append(f"DNS Resolution failed: {str(e)}")
        print(f"[-] Could not resolve domain: {e}")
        
    # Basic IP info lookup via free public API (ip-api.com) if IP is valid
    if recon_data["ip_address"] != "N/A":
        try:
            url = f"http://ip-api.com/json/{recon_data['ip_address']}"
            req = urllib.request.Request(url, headers={'User-Agent': 'TrinTech-OSINT/1.0'})
            with urllib.request.urlopen(req, timeout=3) as response:
                geo_data = json.loads(response.read().decode())
                if geo_data.get("status") == "success":
                    recon_data["hosting_info"] = {
                        "country": geo_data.get("country"),
                        "region": geo_data.get("regionName"),
                        "isp": geo_data.get("isp"),
                        "org": geo_data.get("org")
                    }
                    print(f"[+] Hosting ISP: {geo_data.get('isp')} ({geo_data.get('country')})")
        except Exception:
            recon_data["notes"].append("Geo/ISP lookup skipped or timed out.")

    output_filename = f"Trintech_OSINT_{clean_domain.replace('.', '_')}.json"
    with open(output_filename, "w") as f:
        json.dump(recon_data, f, indent=4)
        
    print(f"[+] OSINT reconnaissance report saved: {output_filename}")
    return output_filename

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "trintechdigitaldefense.github.io"
    perform_recon(target)
