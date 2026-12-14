# NetSentry

**A Python TCP network reconnaissance scanner for authorized security assessments.**

NetSentry identifies open, closed, and unresponsive TCP ports on target systems you are permitted to test. The project demonstrates core networking concepts, TCP connection handling, service identification, command-line interface design, JSON reporting, and automated testing.

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Tests](https://img.shields.io/badge/tests-unittest-informational)

---

## Table of Contents

- [Features](#features)
- [Technologies](#technologies)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Scan Results](#scan-results)
- [JSON Reporting](#json-reporting)
- [Running Tests](#running-tests)
- [Limitations](#limitations)
- [Responsible Use](#responsible-use)

---

## Features

- TCP port scanning using Python sockets
- IPv4 hostname resolution
- Open, closed, and filtered/unresponsive port classification
- Common service identification based on port numbers
- Custom port ranges and individual port selection
- Configurable connection timeout
- JSON scan report generation
- Input validation and error handling
- Automated unit tests

## Technologies

- Python 3
- Socket programming
- TCP/IP networking
- JSON
- `argparse`
- `unittest`
- Git and GitHub

## Project Structure

```text
NetSentry/
├── config.py
├── scanner.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── reports/
│   └── .gitkeep
└── tests/
    └── test_scanner.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/MeowWhoLaughs/NetSentry.git
cd NetSentry
```

No third-party Python packages are required.

## Usage

Scan the default ports on your local computer:

```bash
python main.py
```

Scan specific ports:

```bash
python main.py --target 127.0.0.1 --ports 22,80,443
```

Scan a port range:

```bash
python main.py --target 127.0.0.1 --ports 1-100
```

Set a custom timeout (in seconds):

```bash
python main.py --target 127.0.0.1 --ports 80,443 --timeout 2
```

Set a custom report location:

```bash
python main.py --target 127.0.0.1 --ports 80 --output reports/custom_report.json
```

## Scan Results

NetSentry classifies each TCP connection attempt into one of the following categories:

| Status | Meaning |
|---|---|
| **OPEN** | A TCP connection was successfully established. |
| **CLOSED** | The target refused the connection. |
| **FILTERED** | The connection attempt timed out. |
| **NO_RESPONSE** | Another connection error occurred. |
| **ERROR** | An operating-system error prevented the scan. |

> **Note:** Service identification uses common TCP port mappings. It does not verify the actual application or software version.

## JSON Reporting

Scan results are saved in JSON format and include:

- Target hostname or IP address
- Resolved IPv4 address
- Scan start and completion times
- Scan duration
- Number of scanned ports
- Open ports
- Individual port results and service mappings

## Running Tests

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Limitations

- Supports IPv4 TCP connection scanning only
- Does not perform UDP scanning
- Does not perform operating-system fingerprinting
- Does not verify application versions
- Does not perform vulnerability exploitation
- Sequential scanning can take longer over large port ranges
- A timeout does not prove that a firewall is responsible

## Responsible Use

This tool is intended for **educational purposes and authorized network security assessments**.

Only scan computers and networks you own or have explicit permission to test.

---

*Created as part of a hands-on cybersecurity portfolio project.*
