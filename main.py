#!/usr/bin/env python3
import socket
import sys

def get_inputs():
    print("=== MINI NMAP WORKFLOW ===")
    
    # 1. Input IP/Domain
    target = input("Enter Target IP/Domain: ").strip()
    if not target:
        print("[!] Target cannot be empty.")
        sys.exit(1)
        
    # 2. Ports Selection
    print("\nSelect Scan Type:")
    print("[1] Scan Common Ports (Top 20)")
    print("[2] Scan ALL Ports (1 - 65535) - *Takes longer*")
    choice = input("Choose option (1 or 2): ").strip()
    
    if choice == '1':
        # Standard common ports
        ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 1433, 1521, 3306, 3389, 5432, 8000, 8080, 8443, 9000]
    elif choice == '2':
        ports = list(range(1, 65536))
    else:
        print("[!] Invalid choice. Exiting.")
        sys.exit(1)
        
    return target, ports

def run_scanner(target, ports):
    try:
        target_ip = socket.gethostbyname(target)
        print(f"\n[*] Scanning {target} ({target_ip})...\n")
    except socket.gaierror:
        print(f"[!] Error: Could not resolve host {target}")
        sys.exit(1)

    open_ports = []

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # Fast timeout for efficiency
        
        result = s.connect_ex((target_ip, port))
        if result == 0:
            open_ports.append(port)
            
        s.close()

    # 3. Final Output Logic
    print("-" * 50)
    if open_ports:
        # Output format if ports are open
        ports_str = ", ".join(map(str, open_ports))
        print(f"Scan complete, open ports found: [ {ports_str} ]")
    else:
        # Output format if no ports are open
        print("No open port found")
    print("-" * 50)

if __name__ == "__main__":
    target, ports_to_scan = get_inputs()
    run_scanner(target, ports_to_scan)
  
