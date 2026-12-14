
import socket
import errno

from config import COMMON_SERVICES


def identify_service(port):
    """
    Identify the commonly associated service
    using its TCP port number.
    """

    return COMMON_SERVICES.get(port, "Unknown")


def scan_port(target, port, timeout=1.0):
    """
    Attempt a TCP connection to a target port.
    Return the port, status and service.
    """

    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as sock:

            sock.settimeout(timeout)

            result = sock.connect_ex((target, port))

            if result == 0:
                status = "OPEN"

            elif result in (
                errno.ECONNREFUSED,
                10061
            ):
                status = "CLOSED"

            elif result in (
                errno.ETIMEDOUT,
                10060
            ):
                status = "FILTERED"

            else:
                status = "NO_RESPONSE"

            return {
                "port": port,
                "status": status,
                "service": identify_service(port)
            }

    except socket.timeout:

        status = "FILTERED"

    except socket.gaierror:

        status = "INVALID_HOST"

    except OSError as error:

        return {
            "port": port,
            "status": "ERROR",
            "service": identify_service(port),
            "error": str(error)
        }

    return {
        "port": port,
        "status": status,
        "service": identify_service(port)
    }
