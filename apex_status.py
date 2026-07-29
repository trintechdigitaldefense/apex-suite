import os

def show_status():
    print("==================================================")
    print("      TRINTECH DIGITAL DEFENSE - STATUS DASHBOARD ")
    print("==================================================")
    
    log_path = "apex_logs/decoy_intrusion_log.txt"
    if os.path.exists(log_path):
        print("\n[!] DECOY GRID ALERTS:")
        with open(log_path, "r") as f:
            lines = f.readlines()
            for line in lines[-5:]:
                print(f"  -> {line.strip()}")
    else:
        print("\n[+] Decoy Grid: Active (No intrusion probes logged yet).")
        
    reports = [f for f in os.listdir(".") if f.startswith("Trintech_Audit_") or f.endswith(".txt")]
    if reports:
        print("\n[+] RECENT AUDIT REPORTS FOUND:")
        for r in reports[-3:]:
            print(f"  -> {r}")
    else:
        print("\n[-] No audit reports generated yet. Run python3 main.py")
    print("==================================================")

if __name__ == "__main__":
    show_status()
