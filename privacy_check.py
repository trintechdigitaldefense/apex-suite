import json
from datetime import datetime

def evaluate_privacy_readiness():
    """Evaluates business data privacy controls aligned with regional data protection frameworks."""
    print("==================================================")
    print("   TRINTECH - DATA PRIVACY READINESS ASSESSMENT   ")
    print("==================================================")
    print("Evaluating compliance with regional data privacy standards (e.g., T&T Data Protection Act)...")
    
    questions = [
        ("DP-01", "Does the business have a published Privacy Notice informing customers what personal data is collected?"),
        ("DP-02", "Is customer personal data (names, emails, payment info) protected against unauthorized access?"),
        ("DP-03", "Are there defined data retention and secure deletion policies for obsolete client records?"),
        ("DP-04", "Can customers request access to, correction of, or deletion of their personal records?"),
        ("DP-05", "Is staff access to customer databases restricted on a strict need-to-know basis?")
    ]
    
    compliant_count = 0
    findings = []
    
    for q_id, q_text in questions:
        print(f"\n[{q_id}] {q_text}")
        ans = input("Status [y = Compliant / n = Needs Improvement]: ").strip().lower()
        if ans == 'y':
            status = "Compliant"
            compliant_count += 1
        else:
            status = "Needs Improvement"
            
        findings.append({
            "control_id": q_id,
            "question": q_text,
            "status": status
        })
        
    score = int((compliant_count / len(questions)) * 100)
    
    report = {
        "timestamp": datetime.now().isoformat(),
        "assessment_type": "Data Privacy Readiness (T&T DPA Baseline)",
        "privacy_readiness_score": score,
        "findings": findings
    }
    
    filename = "Trintech_Privacy_Assessment.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
        
    print(f"\n[+] Privacy Assessment Completed. Score: {score}%")
    print(f"[+] Report saved to {filename}")
    return filename

if __name__ == "__main__":
    evaluate_privacy_readiness()
