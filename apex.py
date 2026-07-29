import sys
import os

def show_banner():
    print("==================================================")
    print("      TRINTECH DIGITAL DEFENSE - APEX SUITE       ")
    print("==================================================")
    print(" [1] Run Automated Network & Asset Audit (Full Suite)")
    print(" [2] Launch Decoy Grid (Intrusion Trap)")
    print(" [3] View Status Dashboard & Logs")
    print(" [4] Run Server Hardening Script")
    print(" [5] Run Web Header & SSL Security Audit")
    print(" [6] Run ISMS & Security Controls Compliance Audit")
    print(" [7] Generate Client Commercial Proposal & Invoice")
    print(" [8] Run OSINT Domain Recon")
    print(" [9] Generate Master Executive Dossier")
    print(" [10] Manage Client Pipeline (CRM Tracker)")
    print(" [11] View Historical Audit Vault")
    print(" [12] Generate HTML Executive Dashboard (.html)")
    print(" [13] Run Local Subnet & Host Discovery Sweep")
    print(" [14] Run Regional Data Privacy Readiness Audit")
    print(" [15] Exit")
    print("==================================================")

def main():
    while True:
        show_banner()
        choice = input("Select an option [1-15]: ").strip()
        
        if choice == "1":
            target = input("Enter target IP or Domain (default 127.0.0.1): ").strip()
            if not target:
                target = "127.0.0.1"
            os.system(f"python3 main.py {target}")
        elif choice == "2":
            os.system("python3 decoy_grid.py")
        elif choice == "3":
            os.system("python3 apex_status.py")
        elif choice == "4":
            scripts = [f for f in os.listdir(".") if f.startswith("Trintech_Hardening_") and f.endswith(".sh")]
            if scripts:
                print("\n[+] Available Hardening Scripts:")
                for idx, s in enumerate(scripts, 1):
                    print(f"  [{idx}] {s}")
                sel = input("Select script number to run: ").strip()
                try:
                    chosen_script = scripts[int(sel)-1]
                    os.system(f"sudo bash {chosen_script}")
                except (ValueError, IndexError):
                    print("[-] Invalid selection.")
            else:
                print("[-] No hardening scripts found. Run an audit first (Option 1).")
        elif choice == "5":
            target_url = input("Enter website URL to audit (default trintechdigitaldefense.github.io): ").strip()
            if not target_url:
                target_url = "trintechdigitaldefense.github.io"
            os.system(f"python3 web_audit.py {target_url}")
        elif choice == "6":
            os.system("python3 compliance_audit.py")
        elif choice == "7":
            c_name = input("Enter client name (default Local Business Client): ").strip()
            if not c_name:
                c_name = "Local Business Client"
            c_email = input("Enter client email/contact (default client@business.tt): ").strip()
            if not c_email:
                c_email = "client@business.tt"
            os.system(f"python3 proposal_generator.py \"{c_name}\" \"{c_email}\"")
        elif choice == "8":
            target_domain = input("Enter target domain for OSINT recon (default trintechdigitaldefense.github.io): ").strip()
            if not target_domain:
                target_domain = "trintechdigitaldefense.github.io"
            os.system(f"python3 osint_recon.py {target_domain}")
        elif choice == "9":
            c_name = input("Enter client name for dossier (default Local Business Client): ").strip()
            if not c_name:
                c_name = "Local Business Client"
            os.system(f"python3 master_report.py \"{c_name}\"")
        elif choice == "10":
            sub = input("[1] View Client Pipeline\n[2] Add New Client\nSelect action [1-2]: ").strip()
            if sub == "2":
                name = input("Enter client name: ").strip()
                contact = input("Enter contact info (email/phone): ").strip()
                status = input("Enter status (default New Lead): ").strip()
                if not status:
                    status = "New Lead"
                os.system(f"python3 client_tracker.py add \"{name}\" \"{contact}\" \"{status}\"")
            else:
                os.system("python3 client_tracker.py")
        elif choice == "11":
            os.system("python3 audit_vault.py view")
        elif choice == "12":
            c_name = input("Enter client name for HTML dashboard (default Local Business Client): ").strip()
            if not c_name:
                c_name = "Local Business Client"
            os.system(f"python3 html_dashboard.py \"{c_name}\"")
        elif choice == "13":
            prefix = input("Enter local subnet prefix (default 192.168.1): ").strip()
            if not prefix:
                prefix = "192.168.1"
            os.system(f"python3 net_mapper.py {prefix}")
        elif choice == "14":
            os.system("python3 privacy_check.py")
        elif choice == "15":
            print("[*] Exiting Apex Suite. Stay secure.")
            sys.exit(0)
        else:
            print("[-] Invalid option. Please select 1 through 15.")
        
        input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    main()
