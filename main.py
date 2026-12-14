
import argparse
import json
import socket

from datetime import datetime
from pathlib import Path

from config import (
    DEFAULT_TARGET,
    DEFAULT_TIMEOUT,
    DEFAULT_PORTS
)

from scanner import scan_port


def parse_ports(port_spec):
    """
    Convert a port specification into a list
    of valid TCP port numbers.

    Examples:
    1-100
    22,80,443
    22,80,8000-8010
    """

    if not port_spec:
        return list(DEFAULT_PORTS)

    ports = []

    try:
        parts = port_spec.split(",")

        for part in parts:

            part = part.strip()

            if "-" in part:

                start, end = map(int, part.split("-", 1))

                if start > end:
                    raise ValueError("Invalid port range.")

                ports.extend(range(start, end + 1))

            else:

                ports.append(int(part))

        if any(port < 1 or port > 65535 for port in ports):
            raise ValueError("Ports must be between 1 and 65535.")

        if not ports:
            raise ValueError("No ports provided.")

        # Remove duplicate ports
        return list(dict.fromkeys(ports))

    except ValueError as error:
        raise ValueError(f"Invalid port specification: {error}")


def main():

    parser = argparse.ArgumentParser(
        description="NetSentry TCP Network Scanner"
    )

    parser.add_argument(
        "--target",
        default=DEFAULT_TARGET,
        help="Target IP address or hostname"
    )

    parser.add_argument(
        "--ports",
        default=None,
        help="Ports to scan, e.g. 1-100 or 22,80,443"
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="Connection timeout in seconds"
    )

    parser.add_argument(
        "--output",
        default="reports/scan_report.json",
        help="Path for the JSON report"
    )

    args = parser.parse_args()

    # Validate timeout
    if args.timeout <= 0 or args.timeout > 30:
        parser.error("Timeout must be greater than 0 and at most 30 seconds.")

    # Parse requested ports
    try:
        ports = parse_ports(args.ports)

    except ValueError as error:
        parser.error(str(error))

    # Resolve hostname to IPv4 address
    try:
        resolved_ip = socket.gethostbyname(args.target)

    except socket.gaierror:
        parser.error("Could not resolve the target hostname.")

    print("\n========== NETSENTRY ==========")

    print("Target:", args.target)
    print("Resolved IP:", resolved_ip)
    print("Ports to scan:", len(ports))
    print("Timeout:", args.timeout, "seconds")

    print("\nStarting TCP scan...\n")

    # Record scan start time
    start_time = datetime.now().astimezone()

    results = []

    # Scan each requested port
    for port in ports:

        result = scan_port(
            resolved_ip,
            port,
            args.timeout
        )

        results.append(result)

        print(
            f"Port: {result['port']:<5} "
            f"Status: {result['status']:<12} "
            f"Service: {result['service']}"
        )

    # Record scan completion time
    end_time = datetime.now().astimezone()

    duration = (end_time - start_time).total_seconds()

    # Count open ports
    open_ports = [
        result["port"]
        for result in results
        if result["status"] == "OPEN"
    ]

    # Prepare report
    report = {
        "tool": "NetSentry",
        "target": args.target,
        "resolved_ip": resolved_ip,
        "scan_started": start_time.isoformat(),
        "scan_finished": end_time.isoformat(),
        "duration_seconds": round(duration, 2),
        "total_ports_scanned": len(results),
        "open_ports": open_ports,
        "results": results
    }

    # Create report directory
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save JSON report
    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(report, file, indent=4)

    print("\n========== SCAN SUMMARY ==========")

    print("Total ports scanned:", len(results))
    print("Open ports:", len(open_ports))
    print("Scan duration:", duration, "seconds")

    print("\nOpen ports found:", open_ports)

    print("\nReport saved to:", output_path)

    print("\n========== SCAN COMPLETED ==========")


if __name__ == "__main__":
    main()
