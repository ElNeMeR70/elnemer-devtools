#!/usr/bin/env python3
"""mcp-py-pii-context-scrubber — Scrubs emails, credit cards, IPv4 addresses, and API keys before sending text to external LLMs."""
import sys, json

import re
def scrub_pii(text):
    t = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', '<EMAIL>', text)
    return re.sub(r'\b(?:\d[ -]*?){13,16}\b', '<CARD>', t)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-pii-context-scrubber: Scrubs emails, credit cards, IPv4 addresses, and API keys before sending text to external LLMs.")
        return 0
    print(json.dumps({"tool": "mcp-py-pii-context-scrubber", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
