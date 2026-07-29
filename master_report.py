import os
import glob
from datetime import datetime

def generate_master_dossier(client_name="Client"):
    """Compiles all individual module outputs (Network, Web, Compliance, OSINT) into a single Master Executive Dossier."""
    print(f"[*] Compiling Master Executive Dossier for: {client_name}")
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dossier_filename = f"Trintech_Master_Dossier_{client_name.replace(' ', '_')}.txt"
    
    dossier_lines = []
    dossier_lines.append("==================================================")
    dossier_lines.append("     TRINTECH DIGITAL DEFENSE - MASTER DOSSIER    ")
    dossier_lines.append("==================================================")
    dossier_lines.append(f"Generated On: {timestamp}")
    dossier_lines.append(f"Target Client: {client_name}")
    dossier_lines.append("Auditor: TrinTech Digital Defense")
    dossier_lines.append("Contact: +1-868-362-0679 | trintechdigitaldefense.github.io")
    dossier_lines.append("==================================================\n")
    
    # 1. Gather OSINT reports
    dossier_lines.append("--------------------------------------------------")
    dossier_lines.append("1. OSINT & RECONNAISSANCE SUMMARY")
    dossier_lines.append("--------------------------------------------------")
    osint_files = glob.glob("Trintech_OSINT_*.json")
    if osint_files:
        for f_name in osint_files:
            dossier_lines.append(f"Found OSINT Data File: {f_name}")
            with open(f_name, "r") as f:
                dossier_lines.append(f.read())
    else:
        dossier_lines.append("No OSINT JSON reports found in current directory.")
    dossier_lines.append("\n")
    
    # 2. Gather Network Audit reports
    dossier_lines.append("--------------------------------------------------")
    dossier_lines.append("2. NETWORK & PORT AUDIT REPORTS")
    dossier_lines.append("--------------------------------------------------")
    audit_files = glob.glob("Trintech_Audit_*.txt")
    if audit_files:
        for f_name in audit_files:
            if "Master_Dossier" not in f_name:
                dossier_lines.append(f"--- Report File: {f_name} ---")
                with open(f_name, "r") as f:
                    dossier_lines.append(f.read())
    else:
        dossier_lines.append("No network audit reports found.")
    dossier_lines.append("\n")
    
    # 3. Gather Remediation Scripts summary
    dossier_lines.append("--------------------------------------------------")
    dossier_lines.append("3. REMEDIATION & HARDENING ACTIONS")
    dossier_lines.append("--------------------------------------------------")
    hardening_files = glob.glob("Trintech_Hardening_*.sh")
    if hardening_files:
        for f_name in hardening_files:
            dossier_lines.append(f"[+] Automated Hardening Script Available: {f_name}")
    else:
        dossier_lines.append("[-] No hardening scripts generated yet.")
    dossier_lines.append("\n")
    
    dossier_lines.append("==================================================")
    dossier_lines.append("END OF MASTER DOSSIER - TRINTECH DIGITAL DEFENSE")
    dossier_lines.append("==================================================")
    
    full_content = "\n".join(dossier_lines)
    with open(dossier_filename, "w") as f:
        f.write(full_content)
        
    print(f"[+] Master Executive Dossier successfully compiled: {dossier_filename}")
    return dossier_filename

if __name__ == "__main__":
    import sys
    c_name = sys.argv[1] if len(sys.argv) > 1 else "Local Business Client"
    generate_master_dossier(c_name)
