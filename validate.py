#!/usr/bin/env python3
"""Xgo n8n Automation Starter Pack — workflow validator (v1.3.2).
Checks the 3 workflow files locally: valid JSON, inactive, 4 nodes each,
and every connection points to a node that exists. No n8n needed, no network.
Usage: python3 validate.py --check | --demo | --version | --help
"""
import argparse, json, sys
from pathlib import Path
VERSION = "1.3.2"
HERE = Path(__file__).resolve().parent
FILES = ["01-lead-to-sheet-and-email.json", "02-order-to-invoice-draft.json",
         "03-enquiry-to-log-and-auto-reply.json"]

def check():
    problems, ok = [], 0
    for fname in FILES:
        path = HERE / fname
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            problems.append(f"{fname}: not valid JSON ({exc})"); continue
        names = {n.get("name") for n in data.get("nodes", [])}
        if data.get("active") is not False:
            problems.append(f"{fname}: 'active' must be false so it does nothing until you turn it on")
        if len(data.get("nodes", [])) != 4:
            problems.append(f"{fname}: expected 4 nodes, found {len(data.get('nodes', []))}")
        for src, conns in (data.get("connections") or {}).items():
            for _kind, targets in (conns or {}).items():
                for group in targets or []:
                    for t in group or []:
                        if t.get("node") not in names:
                            problems.append(f"{fname}: connection from '{src}' points to missing node '{t.get('node')}'")
        if data.get("version") != VERSION:
            problems.append(f"{fname}: version should be {VERSION}")
        ok += 1
        print(f"OK  {fname} — {data.get('name')} ({len(names)} nodes, inactive)")
    if problems:
        print("\nProblems:")
        for p in problems: print("  ! " + p)
        return 1
    print(f"\nAll {ok} workflows passed. Safe to import into n8n (still inactive until you turn them on).")
    return 0

def demo():
    print("n8n Automation Starter Pack — sample run (on this device, no accounts needed)")
    print("Lead: Test Person <test@example.com> — 'Hi, I'd like a quote'")
    print("  -> Sheet row: Test Person | test@example.com | (no phone) | Hi, I'd like a quote | 2026-12-10")
    print("  -> Email to owner: 'New lead: Test Person'")
    print("Order: #1001, Sarah Chen, Garden Table x1, $249.00")
    print("  -> Invoice draft to owner (check before sending): Invoice draft — Order #1001 — Sarah Chen, $249.00 AUD")
    print("Enquiry: from alex@example.com — 'Do you deliver to Brisbane?'")
    print("  -> Log row + auto-reply draft for you to check and send.")
    print("Run python3 validate.py --check to verify the workflow files.")
    return 0

def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate the n8n workflow files in this pack.")
    ap.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    ap.add_argument("--check", action="store_true", help="Check all 3 workflow files and exit.")
    ap.add_argument("--demo", action="store_true", help="Show a sample run and exit.")
    args = ap.parse_args(argv)
    if args.demo: return demo()
    return check()

if __name__ == "__main__":
    raise SystemExit(main())
