import json
from datetime import datetime

def evaluate_risk(open_ports):
    """Analyzes open ports and categorizes risks into High, Medium, Low tiers for the dashboard."""
    risk_database = {
        21: {"service": "FTP", "risk": "High", "desc": "Unencrypted file transfer protocol exposed."},
        22: {"service": "SSH", "risk": "Medium", "desc": "Remote shell access open. Ensure key-based auth."},
        80: {"service": "HTTP", "risk": "Low", "desc": "Unencrypted web traffic port open."},
        443: {"service": "HTTPS", "risk": "Low", "desc": "Secure web traffic port open."},
        445: {"service": "SMB", "risk": "High", "desc": "File sharing port exposed, prone to lateral movement."},
        3389: {"service": "RDP", "risk": "High", "desc": "Remote Desktop Protocol exposed to network risks."}
    }
    
    assessed_risks = []
    for port in open_ports:
        if port in risk_database:
            info = risk_database[port]
            assessed_risks.append({
                "port": port,
                "service": info["service"],
                "risk_level": info["risk"],
                "description": info["desc"]
            })
        else:
            assessed_risks.append({
                "port": port,
                "service": "Unknown",
                "risk_level": "Medium",
                "desc": "Unrecognized open port detected."
            })
            
    dashboard_payload = {
        "timestamp": datetime.now().isoformat(),
        "total_open_ports": len(open_ports),
        "findings": assessed_risks
    }
    
    return json.dumps(dashboard_payload, indent=4)

if __name__ == "__main__":
    sample_ports = [22, 80, 3389]
    report = evaluate_risk(sample_ports)
    print(report)
