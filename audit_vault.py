import json
import os
from datetime import datetime

VAULT_FILE = "Trintech_Audit_Vault.json"

def log_audit_to_vault(client_name, target, compliance_score, risk_summary):
    """Logs a completed audit summary into the permanent vault database."""
    vault = []
    if os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "r") as f:
            try:
                vault = json.load(f)
            except json.JSONDecodeError:
                vault = []
                
    record = {
        "record_id": len(vault) + 1,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "client_name": client_name,
        "target": target,
        "compliance_score": compliance_score,
        "risk_summary": risk_summary
    }
    
    vault.append(record)
    with open(VAULT_FILE, "w") as f:
        json.dump(vault, f, indent=4)
        
    print(f"[+] Audit successfully recorded in vault ID #{record['record_id']}")
    return record['record_id']

def view_vault():
    """Displays all historical audit records from the vault."""
    if not os.path.exists(VAULT_FILE):
        print("[-] Audit vault is currently empty.")
        return
        
    with open(VAULT_FILE, "r") as f:
        vault = json.load(f)
        
    print("==================================================")
    print("     TRINTECH DIGITAL DEFENSE - AUDIT VAULT       ")
    print("==================================================")
    for r in vault:
        print(f"[{r['record_id']}] {r['timestamp']} | Client: {r['client_name']} | Target: {r['target']} | Score: {r['compliance_score']}%")
    print("==================================================")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "view":
        view_vault()
    else:
        log_audit_to_vault("Sample Client", "127.0.0.1", "85", "Moderate Risk")
