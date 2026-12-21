# net-triage-cli

A zero-dependency Python CLI toolkit for **network analysis, DNS triage, and authorized connectivity checks**.

## Tools
- **`dns_lookup.py`** — Forward and reverse DNS lookups using Python's standard `socket` library.
- **`port_check.py`** — Lightweight TCP port reachability checks for authorized hosts and lab environments.

## Usage
```bash
python3 dns_lookup.py example.com
python3 dns_lookup.py 93.184.216.34
python3 port_check.py 127.0.0.1 22 80 443
```

## Disclaimer
Intended strictly for educational labs, authorized network testing, and defensive administration.
