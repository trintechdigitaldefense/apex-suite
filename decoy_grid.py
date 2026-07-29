import socket
import datetime
import os

def deploy_decoy_node(host="127.0.0.1", port=2222):
    """Deploys a lightweight decoy trap listener to catch and log unauthorized intrusion probes."""
    print(f"[*] Deploying TrinTech Deception Grid node on {host}:{port}...")
    
    # Ensure logs directory exists
    os.makedirs("apex_logs", exist_ok=True)
    log_file = "apex_logs/decoy_intrusion_log.txt"
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen(5)
        print(f"[+] Decoy active and waiting for hostile probes on port {port}...")
        
        try:
            while True:
                client_sock, client_addr = server.accept()
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                alert_msg = f"[{timestamp}] ALERT: Unauthorized probe detected from IP {client_addr[0]} on decoy port {port}!\n"
                
                print(f"\033[91m{alert_msg.strip()}\033[0m")
                
                # Log the intrusion attempt
                with open(log_file, "a") as f:
                    f.write(alert_msg)
                
                # Send a fake banner to stall the attacker and disconnect gracefully
                try:
                    client_sock.sendall(b"SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.1\r\n")
                except Exception:
                    pass
                client_sock.close()
        except KeyboardInterrupt:
            print("\n[*] Decoy grid node deactivated safely.")

if __name__ == "__main__":
    deploy_decoy_node()
