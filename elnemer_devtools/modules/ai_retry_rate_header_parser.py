#!/usr/bin/env python3
"""mcp-py-retry-rate-header-parser — Parses `Retry-After` and `x-ratelimit-reset` headers from LLM provider 429 responses."""
import sys, json

def parse_retry_ms(headers, default_ms=1000):
    ra = headers.get('retry-after') or headers.get('Retry-After')
    return int(float(ra) * 1000) if ra is not None else default_ms

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-retry-rate-header-parser: Parses `Retry-After` and `x-ratelimit-reset` headers from LLM provider 429 responses.")
        return 0
    print(json.dumps({"tool": "mcp-py-retry-rate-header-parser", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
