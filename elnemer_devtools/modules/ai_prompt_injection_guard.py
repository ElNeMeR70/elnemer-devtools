#!/usr/bin/env python3
"""mcp-py-prompt-injection-guard — Heuristic prompt-injection, system-override, and delimiter-escape detector for AI gateways."""
import sys, json

import re
PAT = re.compile(r'(?i)(ignore (all |previous )?instructions|system prompt|reveal hidden|<\|im_start\|>)' )
def scan_prompt(text):
    m = PAT.findall(text or '')
    return {'blocked': bool(m), 'matches': len(m)}

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-prompt-injection-guard: Heuristic prompt-injection, system-override, and delimiter-escape detector for AI gateways.")
        return 0
    print(json.dumps({"tool": "mcp-py-prompt-injection-guard", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
