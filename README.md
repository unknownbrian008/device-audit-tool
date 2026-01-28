# Device Audit Tool

A cross-platform device auditing tool that collects full system details for security reviews and compliance checks.

## Features

- OS & system info
- CPU, RAM, disk, hardware
- Network interfaces & IPs
- Running processes
- Installed software
- Basic security info
- Export to JSON

## Requirements

- Python 3.8+

Install dependencies:

pip install -r requirements.txt

## Usage

python audit.py

Reports will be saved in `/reports`.

## Output

- audit_<timestamp>.json

## Disclaimer

Use only on systems you own or have permission to audit.
