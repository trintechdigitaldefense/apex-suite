import sys
import os

def generate_outreach_message(client_name, compliance_score="N/A", risk_level="Moderate"):
    """Generates a professional, non-technical WhatsApp or Email outreach message for SMB clients."""
    
    message = f"""Hello {client_name},

This is TrinTech Digital Defense. Following our security review and rapid exposure check, we have compiled your business's baseline risk assessment summary.

- Overall Security Posture: {risk_level}
- Baseline Compliance Score: {compliance_score}%
- Action Required: Immediate hardening recommendations and firewall scripts are ready.

Protecting your client data and local network infrastructure is crucial for business continuity. You can review your complete Executive Dossier and hardening steps by contacting us directly at +1-868-362-0679 or visiting https://trintechdigitaldefense.github.io.

Best regards,
TrinTech Digital Defense
Specialist Cybersecurity Audits & Compliance
"""
    
    filename = f"Trintech_Outreach_{client_name.replace(' ', '_')}.txt"
    with open(filename, "w") as f:
        f.write(message)
        
    print(f"[+] Client outreach message generated: {filename}")
    print("\n--- PREVIEW ---")
    print(message)
    return filename

if __name__ == "__main__":
    c_name = sys.argv[1] if len(sys.argv) > 1 else "Valued Client"
    score = sys.argv[2] if len(sys.argv) > 2 else "70"
    risk = sys.argv[3] if len(sys.argv) > 3 else "Moderate"
    generate_outreach_message(c_name, score, risk)
