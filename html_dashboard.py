import os
import glob
from datetime import datetime

def generate_html_dashboard(client_name="Local Business Client"):
    filename = f"Trintech_Dashboard_{client_name.replace(' ', '_')}.html"
    
    audit_text = "No technical audit file found. Run an audit via Option 1 first."
    audit_files = sorted(glob.glob("Trintech_Audit_*.txt"), key=os.path.getmtime, reverse=True)
    if audit_files:
        with open(audit_files[0], "r") as f:
            audit_text = f.read()

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TrinTech Digital Defense - Executive Security Dossier</title>
    <style>
        :root {{
            --bg-main: #0b0f19;
            --bg-card: #131b2e;
            --border-color: #1e293b;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --accent-blue: #3b82f6;
            --accent-cyan: #06b6d4;
            --risk-low: #10b981;
            --risk-med: #f59e0b;
            --risk-high: #ef4444;
        }}
        * {{ box-sizing: border-box; }}
        body {{
            background-color: var(--bg-main);
            color: var(--text-main);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            margin: 0;
            padding: 40px 20px;
            line-height: 1.6;
        }}
        .wrapper {{
            max-width: 1000px;
            margin: 0 auto;
        }}
        header {{
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 30px 40px;
            margin-bottom: 30px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
        }}
        .brand h1 {{
            margin: 0 0 5px 0;
            font-size: 24px;
            color: var(--text-main);
            letter-spacing: 0.5px;
        }}
        .brand p {{
            margin: 0;
            color: var(--accent-cyan);
            font-size: 14px;
            font-weight: 600;
            text-transform: uppercase;
        }}
        .meta-info {{
            text-align: right;
            font-size: 13px;
            color: var(--text-muted);
        }}
        .meta-info strong {{
            color: var(--text-main);
        }}
        .grid-cards {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .card {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        }}
        .card h3 {{
            margin: 0 0 10px 0;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-muted);
        }}
        .card .value {{
            font-size: 24px;
            font-weight: 700;
            color: var(--text-main);
        }}
        section {{
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        }}
        h2 {{
            margin-top: 0;
            font-size: 18px;
            color: var(--accent-blue);
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        pre {{
            background-color: #090d16;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 20px;
            color: #38bdf8;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            font-size: 13px;
            overflow-x: auto;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        footer {{
            text-align: center;
            font-size: 12px;
            color: var(--text-muted);
            margin-top: 50px;
            border-top: 1px solid var(--border-color);
            padding-top: 20px;
        }}
        @media print {{
            body {{ background-color: #fff; color: #000; padding: 0; }}
            header, section, .card {{ background: #fff; border-color: #ccc; box-shadow: none; color: #000; }}
            pre {{ background: #f8fafc; color: #000; border-color: #ccc; }}
        }}
    </style>
</head>
<body>
    <div class="wrapper">
        <header>
            <div class="brand">
                <h1>TrinTech Digital Defense</h1>
                <p>Executive Security & Compliance Dossier</p>
            </div>
            <div class="meta-info">
                <div>Client Target: <strong>{client_name}</strong></div>
                <div>Assessment Date: <strong>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</strong></div>
                <div>Analyst Contact: <strong>+1-868-362-0679</strong></div>
            </div>
        </header>

        <div class="grid-cards">
            <div class="card">
                <h3>Assessment Status</h3>
                <div class="value" style="color: var(--risk-low);">Verified Complete</div>
            </div>
            <div class="card">
                <h3>Classification</h3>
                <div class="value" style="color: var(--accent-cyan);">Confidential</div>
            </div>
            <div class="card">
                <h3>Framework Standard</h3>
                <div class="value" style="font-size: 18px; margin-top: 4px;">T&T Baseline & ISMS</div>
            </div>
        </div>

        <section>
            <h2>Executive Summary</h2>
            <p>This executive dossier consolidates the network reconnaissance, security posture evaluations, and compliance metrics compiled during the assessment engagement for <strong>{client_name}</strong>. The findings detailed below outline identified vulnerabilities, configuration exposures, and immediate hardening priorities required to secure operational infrastructure.</p>
        </section>

        <section>
            <h2>Technical Audit & Findings Report</h2>
            <pre>{audit_text}</pre>
        </section>

        <footer>
            &copy; 2026 TrinTech Digital Defense. All Rights Reserved. Professional Cybersecurity Audits, Risk Assessments & Compliance Reporting.
        </footer>
    </div>
</body>
</html>
"""
    
    with open(filename, "w") as f:
        f.write(html_content)
        
    print(f"[+] 100% Professional HTML Executive Dashboard generated: {filename}")
    return filename

if __name__ == "__main__":
    import sys
    c_name = sys.argv[1] if len(sys.argv) > 1 else "Local Business Client"
    generate_html_dashboard(c_name)
