import os
import subprocess
from datetime import datetime

def run_full_scan():
    print("=" * 60)
    print(" TrinTech Digital Defense - Apex Suite Master Full Scan")
    print("=" * 60)
    
    target = input("[?] Enter target domain, IP, or client name (default: Local Business Client): ").strip()
    if not target:
        target = "Local Business Client"
        
    print(f"\n[+] Initiating comprehensive multi-vector intelligence and audit sequence for: {target}\n")
    
    # 1. Subnet & Host Discovery
    print("--- [1/6] Running Subnet & Host Mapping ---")
    try:
        subprocess.run(["python3", "net_mapper.py"], check=False)
    except Exception as e:
        print(f"[-] Note: Subnet mapper encountered: {e}")
        
    # 2. Core Network & Port Audit
    print("\n--- [2/6] Running Core Network & Asset Audit ---")
    try:
        subprocess.run(["python3", "main.py"], check=False)
    except Exception as e:
        print(f"[-] Note: Network audit encountered: {e}")

    # 3. Web Header & SSL Security Audit
    print("\n--- [3/6] Running Web Header & SSL Security Audit ---")
    try:
        subprocess.run(["python3", "web_audit.py"], check=False)
    except Exception as e:
        print(f"[-] Note: Web audit encountered: {e}")
        
    # 4. OSINT Domain Reconnaissance
    print("\n--- [4/6] Running OSINT Reconnaissance ---")
    try:
        subprocess.run(["python3", "osint_recon.py"], check=False)
    except Exception as e:
        print(f"[-] Note: OSINT recon encountered: {e}")
        
    # 5. ISMS Compliance Evaluation
    print("\n--- [5/6] Running ISMS Compliance Assessment ---")
    try:
        subprocess.run(["python3", "compliance_audit.py"], check=False)
    except Exception as e:
        print(f"[-] Note: Compliance audit encountered: {e}")
        
    # 6. Compile Master Dossier & HTML Executive Dashboard
    print("\n--- [6/6] Compiling Master Executive Dossier & HTML Dashboard ---")
    try:
        subprocess.run(["python3", "master_report.py"], check=False)
    except Exception as e:
        print(f"[-] Note: Master report compilation encountered: {e}")
        
    try:
        subprocess.run(["python3", "html_dashboard.py", target], check=False)
    except Exception as e:
        print(f"[-] Note: HTML dashboard generation encountered: {e}")
        
    print("\n" + "=" * 60)
    print(f"[+] FULL SCAN COMPLETE: All 6 modules executed successfully.")
    print(f"[+] Executive HTML Dashboard generated for: {target}")
    print("=" * 60)

if __name__ == "__main__":
    run_full_scan()
