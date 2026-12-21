#!/usr/bin/env python3
"""Check TCP port reachability on an authorized target host."""

import argparse
import socket


def check_port(host: str, port: int, timeout: float = 1.5) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="port_check",
        description="Verify open/closed TCP ports on an authorized host.",
    )
    parser.add_argument("host", help="Target hostname or IPv4 address.")
    parser.add_argument(
        "ports",
        nargs="+",
        type=int,
        help="One or more TCP ports to check (e.g., 22 80 443).",
    )
    parser.add_argument("-t", "--timeout", type=float, default=1.5, help="Socket timeout in seconds.")
    args = parser.parse_args()

    print(f"Target: {args.host}\n")
    for port in args.ports:
        status = "OPEN" if check_port(args.host, port, args.timeout) else "CLOSED / FILTERED"
        print(f"  TCP/{port:<5} : {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
