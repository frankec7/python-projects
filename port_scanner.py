#Scans a list of common ports on the local machine and reports which ones are open with the service name.

import socket

target = "127.0.0.1"
ports = [21, 22, 23, 80, 135, 139, 443, 445, 3389]

services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    80: "HTTP",
    135: "Windows RPC",
    139: "NetBIOS",
    443: "HTTPS",
    445: "SMB",
    3389: "Remote Desktop",
}

print("Scanning", target)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    if result == 0:
        print("Port", port, "(" + services[port] + ") is open")
    s.close()

print("Scan complete.")


