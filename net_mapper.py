import subprocess
import sys
import platform
from datetime import datetime
import json

def scan_subnet(subnet_prefix="192.168.1"):
    """Performs a lightweight ARP/ping sweep across a local subnet to discover active assets."""
    print(f"[*] Starting local subnet sweep on prefix: {subnet_prefix}.1-254")
    active_hosts = []
    
    for i in range(1, 255):
        ip = f"{subnet_prefix}.{i}"
        param = "-n" if platform.system().lower() == "windows" else "-c"
        command = ["ping", param, "1", "-W", "1", ip]
        
        try:
            response = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if response.returncode == 0:
                print(f"[+] Active host discovered: {ip}")
                active_hosts.append(ip)
        except Exception:
            pass
            
    report = {
        "timestamp": datetime.now().isoformat(),
        "subnet_scanned": f"{subnet_prefix}.0/24",
        "active_hosts_count": len(active_hosts),
        "active_hosts": active_hosts
    }
    
    filename = f"Trintech_NetMap_{subnet_prefix.replace('.', '_')}.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
        
    print(f"[+] Subnet scan complete. Found {len(active_hosts)} active host(s). Saved to {filename}")
    return filename

if __name__ == "__main__":
    prefix = sys.argv[1] if len(sys.argv) > 1 else "192.168.1"
    scan_subnet(prefix)
