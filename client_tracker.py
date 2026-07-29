import json
import os
from datetime import datetime

DB_FILE = "Trintech_Clients_DB.json"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_client(name, contact, status="New Lead"):
    db = load_db()
    client = {
        "id": len(db) + 1,
        "name": name,
        "contact": contact,
        "status": status,
        "date_added": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db.append(client)
    save_db(db)
    print(f"[+] Client added successfully: {name} [{status}]")

def list_clients():
    db = load_db()
    print("==================================================")
    print("       TRINTECH DIGITAL DEFENSE - CLIENT PIPELINE ")
    print("==================================================")
    if not db:
        print("[-] No clients recorded in pipeline yet.")
    for c in db:
        print(f"[{c['id']}] {c['name']} | Contact: {c['contact']} | Status: {c['status']} | Added: {c['date_added']}")
    print("==================================================")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "add":
        c_name = sys.argv[2] if len(sys.argv) > 2 else "Sample Client"
        c_contact = sys.argv[3] if len(sys.argv) > 3 else "client@domain.tt"
        c_status = sys.argv[4] if len(sys.argv) > 4 else "New Lead"
        add_client(c_name, c_contact, c_status)
    else:
        list_clients()
