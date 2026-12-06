#!/usr/bin/env python3
"""mcp-py-json-toolcall-repair — Deterministic fixer for truncated or trailing-comma LLM JSON tool-call payloads."""
import sys, json

import re, json
def repair_json(raw):
    s = raw.strip().rstrip(',')
    if s.count('{') > s.count('}'): s += '}' * (s.count('{') - s.count('}'))
    if s.count('[') > s.count(']'): s += ']' * (s.count('[') - s.count(']'))
    s = re.sub(r',\s*([}\]])', r'\1', s)
    return json.loads(s)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-json-toolcall-repair: Deterministic fixer for truncated or trailing-comma LLM JSON tool-call payloads.")
        return 0
    print(json.dumps({"tool": "mcp-py-json-toolcall-repair", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
