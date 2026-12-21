#!/usr/bin/env python3
"""Zero-dependency DNS and reverse-DNS lookup utility."""

import argparse
import socket
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="dns_lookup",
        description="Resolve a domain to IP(s) or perform a reverse-DNS lookup on an IP.",
    )
    parser.add_argument("target", help="Domain name or IP address.")
    args = parser.parse_args()

    target = args.target.strip()
    try:
        # Try reverse DNS first if it looks like an IP
        socket.inet_aton(target)
        host, aliases, _ = socket.gethostbyaddr(target)
        print(f"IP       : {target}")
        print(f"Hostname : {host}")
        if aliases:
            print(f"Aliases  : {', '.join(aliases)}")
        return 0
    except OSError:
        pass

    try:
        results = socket.getaddrinfo(target, None)
        ips = sorted({r[4][0] for r in results})
        print(f"Domain : {target}")
        for ip in ips:
            print(f"  -> {ip}")
        return 0
    except socket.gaierror as exc:
        print(f"Lookup failed for {target}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
