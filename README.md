\ **NetSentry** - Network Reconnaissance Scanner



NetSentry is a Python-based TCP network reconnaissance tool designed to identify open, closed, and unresponsive TCP ports on authorized target systems.



The project demonstrates fundamental networking concepts, TCP connection handling, service identification, command-line interfaces, JSON reporting, and automated testing.



\## **Features**



\- TCP port scanning using Python sockets

\- IPv4 hostname resolution

\- Open, closed, and filtered/unresponsive port classification

\- Common service identification based on port numbers

\- Custom port ranges and individual port selection

\- Configurable connection timeout

\- JSON scan report generation

\- Input validation and error handling

\- Automated unit tests



\## Technologies



\- Python 3

\- Socket programming

\- TCP/IP networking

\- JSON

\- Argparse

\- Unittest

\- Git and GitHub



\## Project Structure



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

&#x20;   └── test\_scanner.py

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/MeowWhoLaughs/NetSentry.git

cd NetSentry

```



No third-party Python packages are required.



\## Usage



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



Set a custom timeout:



```bash

python main.py --target 127.0.0.1 --ports 80,443 --timeout 2

```



Set a custom report location:



```bash

python main.py --target 127.0.0.1 --ports 80 --output reports/custom\_report.json

```



\## Scan Results



NetSentry classifies TCP connection attempts into the following categories:



\- \*\*OPEN:\*\* A TCP connection was successfully established.

\- \*\*CLOSED:\*\* The target refused the connection.

\- \*\*FILTERED:\*\* The connection attempt timed out.

\- \*\*NO\_RESPONSE:\*\* Another connection error occurred.

\- \*\*ERROR:\*\* An operating-system error prevented the scan.



Service identification uses common TCP port mappings. It does not verify the actual application or software version.



\## JSON Reporting



Scan results are saved in JSON format and include:



\- Target hostname or IP address

\- Resolved IPv4 address

\- Scan start and completion times

\- Scan duration

\- Number of scanned ports

\- Open ports

\- Individual port results and service mappings



\## Running Tests



Run the automated tests:



```bash

python -m unittest discover -s tests -v

```



\## Limitations



\- Supports IPv4 TCP connection scanning.

\- Does not perform UDP scanning.

\- Does not perform operating-system fingerprinting.

\- Does not verify application versions.

\- Does not perform vulnerability exploitation.

\- Sequential scanning can take longer over large port ranges.

\- A timeout does not prove that a firewall is responsible.



\## Responsible Use



This tool is intended for educational purposes and authorized network security assessments.



Only scan computers and networks you own or have explicit permission to test.



\## Author



Created as part of a hands-on cybersecurity portfolio project.

