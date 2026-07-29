import json
from datetime import datetime

def generate_client_report(json_payload_str, output_filename="Trintech_Executive_Report.txt"):
    """Translates technical scan findings into clear, non-technical business language and generates a client-ready report file."""
    data = json.loads(json_payload_str)
    
    plain_english_map = {
        "FTP": ("File Transfer System", "An older file-sharing door was left wide open. Hackers can use this to drop unauthorized files or steal data."),
        "SSH": ("Secure Remote Admin Door", "A remote administrative entry point was detected. If passwords are weak, outsiders can log straight into the system."),
        "HTTP": ("Unencrypted Web Traffic", "Web pages are being broadcast in plain view, meaning data passing through can be intercepted."),
        "HTTPS": ("Secure Web Traffic", "Encrypted web channel is active and secure."),
        "SMB": ("Network File Sharing", "Internal file-sharing protocol is exposed. This is a primary highway hackers use to jump from one computer to another inside a network."),
        "RDP": ("Remote Desktop Gateway", "A remote desktop window is facing the public internet. If unpatched, it's a prime target for ransomware attacks.")
    }
    
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("TRINTECH DIGITAL DEFENSE - EXECUTIVE RISK REPORT")
    report_lines.append("=" * 60)
    report_lines.append(f"Audit Timestamp: {data.get('timestamp')}")
    report_lines.append(f"Total Vulnerabilities Scanned: {data.get('total_open_ports')}")
    report_lines.append("-" * 60)
    report_lines.append("\n[EXECUTIVE SUMMARY]")
    report_lines.append("This report outlines the current digital perimeter health of your business.")
    report_lines.append("Findings are translated below into plain terms with clear action items.\n")
    
    for finding in data.get("findings", []):
        service = finding["service"]
        port = finding["port"]
        risk = finding["risk_level"]
        
        biz_title, plain_desc = plain_english_map.get(service, ("Network Service", f"An active network service was discovered running on port {port}."))
        
        report_lines.append(f"• Service / Feature: {biz_title} (Port {port})")
        report_lines.append(f"  Risk Level: [{risk.upper()}]")
        report_lines.append(f"  What this means for your business: {plain_desc}")
        
        if risk.lower() == "high":
            report_lines.append("  Recommended Action: IMMEDIATE ACTION REQUIRED. Close this port or restrict access via firewall rules immediately.")
        elif risk.lower() == "medium":
            report_lines.append("  Recommended Action: Review access controls and ensure strong multi-factor authentication is enforced.")
        else:
            report_lines.append("  Recommended Action: Monitor periodically. No immediate risk detected.")
        report_lines.append("-" * 60)
        
    report_lines.append("\nEnd of Report. Prepared by Trintech Digital Defense.")
    
    report_content = "\n".join(report_lines)
    with open(output_filename, "w") as f:
        f.write(report_content)
        
    print(f"[+] Client-ready non-technical report successfully generated: {output_filename}")
    return output_filename

if __name__ == "__main__":
    sample_payload = json.dumps({
        "timestamp": datetime.now().isoformat(),
        "total_open_ports": 3,
        "findings": [
            {"port": 22, "service": "SSH", "risk_level": "Medium", "description": "Remote shell access open."},
            {"port": 445, "service": "SMB", "risk_level": "High", "description": "File sharing port exposed."},
            {"port": 80, "service": "HTTP", "risk_level": "Low", "description": "Web traffic port open."}
        ]
    })
    generate_client_report(sample_payload)
