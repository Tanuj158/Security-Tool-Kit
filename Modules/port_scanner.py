import socket

COMMON_SERVICES = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MYSQL",
    3389: "RDP"
}


def scan_port(ip, port):
    try:
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.5)

        result = sock.connect_ex((ip, port))

        sock.close()

        if result == 0:
            service = COMMON_SERVICES.get(
                port,
                "Unknown"
            )

            return (port, service)

    except Exception:
        pass

    return None


def scan_ports(ip, start_port, end_port):
    open_ports = []

    for port in range(
        start_port,
        end_port + 1
    ):
        result = scan_port(ip, port)

        if result:
            open_ports.append(result)

    return open_ports