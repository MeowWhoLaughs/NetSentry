
import errno
import unittest

from unittest.mock import patch

from scanner import scan_port, identify_service
from main import parse_ports


class TestNetSentry(unittest.TestCase):

    def test_identifies_ssh(self):

        self.assertEqual(
            identify_service(22),
            "SSH"
        )

    def test_unknown_service(self):

        self.assertEqual(
            identify_service(9999),
            "Unknown"
        )

    def test_parses_port_range(self):

        self.assertEqual(
            parse_ports("80-83"),
            [80, 81, 82, 83]
        )

    def test_parses_multiple_ports(self):

        self.assertEqual(
            parse_ports("22,80,443"),
            [22, 80, 443]
        )

    def test_removes_duplicate_ports(self):

        self.assertEqual(
            parse_ports("80,80,443"),
            [80, 443]
        )

    def test_rejects_invalid_ports(self):

        with self.assertRaises(ValueError):
            parse_ports("0,80,70000")

    @patch("scanner.socket.socket")
    def test_detects_open_port(self, mock_socket):

        sock = mock_socket.return_value.__enter__.return_value

        sock.connect_ex.return_value = 0

        result = scan_port("127.0.0.1", 80)

        self.assertEqual(result["status"], "OPEN")

    @patch("scanner.socket.socket")
    def test_detects_closed_port(self, mock_socket):

        sock = mock_socket.return_value.__enter__.return_value

        sock.connect_ex.return_value = errno.ECONNREFUSED

        result = scan_port("127.0.0.1", 80)

        self.assertEqual(result["status"], "CLOSED")

    @patch("scanner.socket.socket")
    def test_detects_filtered_port(self, mock_socket):

        sock = mock_socket.return_value.__enter__.return_value

        sock.connect_ex.return_value = errno.ETIMEDOUT

        result = scan_port("127.0.0.1", 80)

        self.assertEqual(result["status"], "FILTERED")


if __name__ == "__main__":
    unittest.main()
