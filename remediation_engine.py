import json
import os
from datetime import datetime

def generate_remediation_script(risk_json_str, output_filename="Trintech_Hardening_Script.sh"):
    """Generates an automated Linux server hardening and firewall script based on audit findings."""
    
    try:
        data = json.loads(risk_json_str)
        findings = data.get("findings", [])
    except Exception:
        findings = []
        
    script_lines = []
    script_lines.append("#!/bin/bash")
    script_lines.append("# ==================================================")
    script_lines.append("# TRINTECH DIGITAL DEFENSE - AUTOMATED HARDENING SCRIPT")
    script_lines.append(f"# Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    script_lines.append("# ==================================================")
    script_lines.append("echo '[*] Starting automated server hardening and firewall lockdown...'")
    script_lines.append("")
    script_lines.append("# Ensure UFW firewall is installed and enabled")
    script_lines.append("sudo apt-get update && sudo apt-get install -y ufw")
    script_lines.append("sudo ufw default deny incoming")
    script_lines.append("sudo ufw default allow outgoing")
    script_lines.append("")
    
    # Process open ports and findings to build remediation steps
    for f in findings:
        port = f.get("port")
        service = f.get("service", "unknown")
        risk = f.get("risk", "Low")
        
        if risk in ["High", "Critical"] and port:
            script_lines.append(f"# High-risk finding: Port {port} ({service})")
            script_lines.append(f"echo '[!] Securing high-risk service on port {port} ({service})'")
            script_lines.append(f"sudo ufw deny {port}/tcp")
            script_lines.append("")
            
    script_lines.append("echo '[*] Enabling UFW firewall rules...'")
    script_lines.append("sudo ufw --force enable")
    script_lines.append("echo '[+] Server hardening sequence successfully completed!'")
    
    script_content = "\n".join(script_lines)
    
    with open(output_filename, "w") as f:
        f.write(script_content)
        
    os.chmod(output_filename, 0o755)
    print(f"[+] Automated hardening script generated: {output_filename}")
    return output_filename

if __name__ == "__main__":
    sample_risk = json.dumps({
        "findings": [{"port": 21, "service": "ftp", "risk": "High"}]
    })
    generate_remediation_script(sample_risk)
