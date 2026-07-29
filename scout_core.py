import socket
import concurrent.futures
from datetime import datetime

def scan_port(target_ip, port):
    """Probes a single port on the target IP stealthily."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                return port
    except Exception:
        pass
    return None

def run_asset_audit(target_ip, ports_to_check=[21, 22, 80, 443, 445, 3389]):
    """Runs a multi-threaded lightweight audit on common business ports."""
    print(f"[*] Deploying scouting unit to target: {target_ip}")
    print(f"[*] Audit initiated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    open_ports = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        futures = {executor.submit(scan_port, target_ip, port): port for port in ports_to_check}
        for future in concurrent.futures.as_completed(futures):
            port = futures[future]
            if future.result():
                open_ports.append(port)
                
    print(f"[+] Scan complete. Open ports detected: {open_ports}")
    return open_ports

if __name__ == "__main__":
    target = "127.0.0.1" 
    run_asset_audit(target)
