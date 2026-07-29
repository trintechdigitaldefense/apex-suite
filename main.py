import sys
import json
from scout_core import run_asset_audit
from risk_engine import evaluate_risk
from report_engine import generate_client_report
from remediation_engine import generate_remediation_script
from web_audit import check_web_security
from compliance_audit import evaluate_compliance
from osint_recon import perform_recon
from master_report import generate_master_dossier

def main():
    print("==================================================")
    print("      TRINTECH DIGITAL DEFENSE - APEX ENGINE      ")
    print("==================================================")
    
    target = "127.0.0.1"
    if len(sys.argv) > 1:
        target = sys.argv[1]
        
    print(f"[*] Starting complete automated audit sequence for: {target}")
    
    # Step 1: OSINT Recon if domain is provided
    if "." in target and not target.replace(".", "").isdigit():
        perform_recon(target)
    
    # Step 2: Scout network assets
    scan_target = "127.0.0.1" if ("." in target and not target.replace(".", "").isdigit()) or "http" in target else target
    open_ports = run_asset_audit(scan_target)
    
    # Step 3: Evaluate risk tiers
    risk_json = evaluate_risk(open_ports)
    
    # Step 4: Run compliance baseline controls audit
    print("[*] Evaluating ISMS & foundational security controls...")
    compliance_json_str = evaluate_compliance()
    compliance_data = json.loads(compliance_json_str)
    print(f"[+] Baseline Compliance Score Calculated: {compliance_data['compliance_score']}%")
    
    # Step 5: Optional Web Security Audit if domain/URL is provided
    if "." in target and not target.replace(".", "").isdigit():
        print(f"[*] Running integrated web security audit for {target}...")
        web_report = check_web_security(target)
        print(web_report)
    
    # Step 6: Generate client-ready non-technical report
    safe_target_name = target.replace('.', '_').replace('https://', '').replace('http://', '').replace('/', '')
    report_file = generate_client_report(risk_json, output_filename=f"Trintech_Audit_{safe_target_name}.txt")
    
    # Step 7: Generate automated hardening/remediation script
    hardening_file = generate_remediation_script(risk_json, output_filename=f"Trintech_Hardening_{safe_target_name}.sh")
    
    # Step 8: Compile Master Dossier
    dossier_file = generate_master_dossier(client_name=target)
    
    print(f"\n[+] Audit sequence successfully completed!")
    print(f"[+] Client report ready at: {report_file}")
    print(f"[+] Hardening script ready at: {hardening_file}")
    print(f"[+] Master Executive Dossier compiled at: {dossier_file}")

if __name__ == "__main__":
    main()
