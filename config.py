
# NetSentry Configuration

# Default target: your own computer
DEFAULT_TARGET = "127.0.0.1"

# Maximum time to wait for a TCP connection
DEFAULT_TIMEOUT = 1.0

# Ports scanned when no custom ports are specified
DEFAULT_PORTS = [
    21, 22, 23, 25, 53,
    80, 443, 445, 3306,
    3389, 5432, 8080
]

# Common TCP port and service mappings
COMMON_SERVICES = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-ALT"
}
