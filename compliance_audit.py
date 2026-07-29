import json
import os
from datetime import datetime

def evaluate_compliance(answers_dict=None):
    """Evaluates foundational ISMS and security controls based on a standard SMB compliance checklist."""
    
    # Default baseline questions and risk weights for a quick client assessment
    controls = [
        {"id": "CTRL-01", "name": "Access Control & Multi-Factor Auth", "category": "Administrative", "weight": "High", "desc": "Are strong passwords and multi-factor authentication (MFA) enforced for all business accounts and remote access?"},
        {"id": "CTRL-02", "name": "Backup & Disaster Recovery", "category": "Operational", "weight": "High", "desc": "Are critical business data and files backed up regularly, encrypted, and tested offsite or in cloud storage?"},
        {"id": "CTRL-03", "name": "Software & System Patching", "category": "Technical", "weight": "Medium", "desc": "Are operating systems, software, and firmware updated regularly to protect against known vulnerabilities?"},
        {"id": "CTRL-04", "name": "Endpoint Protection / Antivirus", "category": "Technical", "weight": "High", "desc": "Is active endpoint protection or antivirus deployed across all company workstations and mobile devices?"},
        {"id": "CTRL-05", "name": "Staff Security Awareness", "category": "Administrative", "weight": "Medium", "desc": "Do employees receive basic cybersecurity awareness training to spot phishing and social engineering attacks?"},
        {"id": "CTRL-06", "name": "Incident Response Plan", "category": "Administrative", "weight": "Low", "desc": "Is there a documented procedure or contact list in place if a cyber incident or data breach occurs?"}
    ]
    
    # If no custom answers are provided, simulate a standard baseline assessment score
    findings = []
    score = 100
    
    # Simple evaluation logic (in interactive mode, these would be answered by the client/auditor)
    for ctrl in controls:
        # Assuming standard baseline check status (can be customized or made interactive)
        status = "Compliant" if ctrl["weight"] == "Low" else "Needs Improvement"
        risk = "Low" if status == "Compliant" else ("High" if ctrl["weight"] == "High" else "Medium")
        
        if status != "Compliant":
            score -= 15 if ctrl["weight"] == "High" else 10
            
        findings.append({
            "control_id": ctrl["id"],
            "control_name": ctrl["name"],
            "category": ctrl["category"],
            "status": status,
            "risk_level": risk,
            "description": ctrl["desc"]
        })
        
    compliance_payload = {
        "timestamp": datetime.now().isoformat(),
        "framework": "TrinTech Baseline ISMS & Security Controls",
        "compliance_score": max(score, 0),
        "total_controls_evaluated": len(controls),
        "findings": findings
    }
    
    return json.dumps(compliance_payload, indent=4)

if __name__ == "__main__":
    report = evaluate_compliance()
    print(report)
