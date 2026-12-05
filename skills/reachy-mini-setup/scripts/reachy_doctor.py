#!/usr/bin/env python3
"""Read-only connection check for a Reachy Mini robot.

Finds the robot on the network and prints what its software reports.
It never changes anything on the robot. Python 3.8+, standard library only.

Usage:
    python3 reachy_doctor.py                 # try reachy-mini.local and the hotspot address
    python3 reachy_doctor.py 192.168.1.42    # check a specific address
    python3 reachy_doctor.py --scan          # also sweep this computer's /24 network for robots
    python3 reachy_doctor.py --lite          # check a Lite or simulator on this computer
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import socket
import sys
import urllib.error
import urllib.request

PORT = 8000
MDNS_NAME = "reachy-mini.local"
HOTSPOT_ADDRESS = "10.42.0.1"  # usual address of the robot while it broadcasts reachy-mini-ap

# (label, path, wireless_only). Wireless-only routes are served at the root, the rest under /api.
CHECKS = [
    ("Daemon status", "/api/daemon/status", False),
    ("Motor mode", "/api/motors/status", False),
    ("Wi-Fi status", "/wifi/status", True),
    ("Last Wi-Fi error", "/wifi/error", True),
    ("Software update", "/update/available", True),
]


def fetch(host: str, path: str, timeout: float = 4.0):
    """Return (ok, parsed_json_or_error_text)."""
    url = f"http://{host}:{PORT}{path}"
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", "replace")
            try:
                return True, json.loads(body)
            except ValueError:
                return True, body[:300]
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:  # timeouts, refused connections, DNS failures
        return False, f"{type(e).__name__}: {e}"


def port_open(host: str, timeout: float = 0.4) -> bool:
    try:
        with socket.create_connection((host, PORT), timeout=timeout):
            return True
    except OSError:
        return False


def local_ipv4() -> str | None:
    """IPv4 address this computer uses on its main network (no packets are sent)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()


def scan_subnet() -> list[str]:
    ip = local_ipv4()
    if not ip:
        print("  Could not work out this computer's network address; skipping scan.")
        return []
    prefix = ip.rsplit(".", 1)[0]
    print(f"  Scanning {prefix}.1-254 for port {PORT} (this computer is {ip}) ...")
    hosts = [f"{prefix}.{i}" for i in range(1, 255)]
    found = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=64) as pool:
        for host, is_open in zip(hosts, pool.map(port_open, hosts)):
            if is_open and fetch(host, "/api/daemon/status", 2.0)[0]:
                found.append(host)
    return found


def report(host: str) -> bool:
    print(f"\n=== {host} ===")
    ok, status = fetch(host, "/api/daemon/status")
    if not ok:
        print(f"  No Reachy Mini daemon answered here ({status}).")
        return False
    for label, path, _wireless_only in CHECKS:
        ok, data = fetch(host, path)
        if ok:
            text = json.dumps(data, indent=2) if not isinstance(data, str) else data
            print(f"  {label}:")
            for line in text.splitlines():
                print(f"    {line}")
        else:
            print(f"  {label}: not available ({data})")
    print(f"  API explorer: http://{host}:{PORT}/docs")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="Read-only Reachy Mini connection check")
    ap.add_argument("host", nargs="?", help="robot IP address or hostname")
    ap.add_argument("--scan", action="store_true", help="sweep the local /24 network")
    ap.add_argument("--lite", action="store_true", help="check localhost (Lite or simulator)")
    args = ap.parse_args()

    if args.host:
        candidates = [args.host]
    elif args.lite:
        candidates = ["127.0.0.1"]
    else:
        candidates = [MDNS_NAME, HOTSPOT_ADDRESS]

    print("Reachy Mini connection check (read-only)")
    found = [h for h in candidates if report(h)]

    if not found and args.scan:
        for host in scan_subnet():
            if report(host):
                found.append(host)

    print()
    if found:
        print(f"Robot reachable at: {', '.join(found)}")
        return 0
    print("No robot found. Things to check:")
    print("  1. Is the robot on (green light by the power button) and has it had a minute or two to start up?")
    print("  2. Is this computer on the same Wi-Fi network as the robot (not a guest network)?")
    print("  3. If the robot has not been set up yet, join its own Wi-Fi network 'reachy-mini-ap' first.")
    print("  4. Run again with --scan, or pass the robot's IP address from your router's device list.")
    print("  5. A Wireless robot is NOT reachable over a plain USB-C cable.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
