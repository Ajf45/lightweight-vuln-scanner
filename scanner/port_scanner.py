import socket

Common_ports = [21, 22, 23, 25, 53, 80, 110, 119, 143, 443, 993, 995, 3306, 8080]

def scan_ports(hostname):
    open_ports = []

    for port in Common_ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((hostname, port))
            if result == 0:
                open_ports.append(port)
            sock.close()
        except Exception:
            continue

    return open_ports
