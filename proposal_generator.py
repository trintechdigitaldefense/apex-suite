import os
from datetime import datetime

def generate_proposal(client_name, client_email, service_type="Rapid Hacker-Exposure Assessment", price_ttd=100.00):
    """Generates a professional commercial proposal and invoice text file for a client."""
    
    timestamp = datetime.now().strftime("%Y-%m-%d")
    invoice_number = f"TTD-{datetime.now().strftime('%Y%m%d')}-01"
    
    proposal_content = f"""==================================================
       TRINTECH DIGITAL DEFENSE - COMMERCIAL PROPOSAL
==================================================
Date: {timestamp}
Invoice / Reference ID: {invoice_number}

Prepared For:
Client Name: {client_name}
Contact: {client_email}

Issued By:
Trintech Digital Defense
Specialist Cybersecurity Audits & Compliance
Website: https://trintechdigitaldefense.github.io
WhatsApp / Direct: +1-868-362-0679

--------------------------------------------------
[1] SCOPE OF SERVICES
--------------------------------------------------
Selected Service: {service_type}
Description: Comprehensive digital perimeter check, open port risk discovery, plain-english executive risk reporting, and immediate remediation guidance designed to secure your business against unauthorized access.

--------------------------------------------------
[2] PRICING & COMMERCIAL TERMS
--------------------------------------------------
Service Fee: ${price_ttd:.2f} TTD
Payment Terms: Due upon delivery of the Executive Risk Report and Hardening Guidance.
Accepted Payment Methods: Bank Transfer / Mobile Pay / Local Cash

--------------------------------------------------
[3] NEXT STEPS & ACCEPTANCE
--------------------------------------------------
To approve this assessment and initiate the audit sequence:
1. Confirm acceptance via WhatsApp (+1-868-362-0679) or email.
2. Provide authorized IP address or domain target.
3. Receive your certified Trintech Digital Defense Executive Report within 24 hours.

==================================================
Confidentiality Notice: The information contained in this proposal is strictly confidential and intended solely for the use of the individual or entity named above.
==================================================
"""

    filename = f"Trintech_Proposal_{client_name.replace(' ', '_')}.txt"
    with open(filename, "w") as f:
        f.write(proposal_content)
        
    print(f"[+] Client proposal and invoice successfully generated: {filename}")
    return filename

if __name__ == "__main__":
    import sys
    c_name = sys.argv[1] if len(sys.argv) > 1 else "Local Business Client"
    c_email = sys.argv[2] if len(sys.argv) > 2 else "client@business.tt"
    generate_proposal(c_name, c_email)
