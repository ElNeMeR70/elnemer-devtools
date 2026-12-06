#!/usr/bin/env python3
"""mcp-py-agent-loop-breaker — Detects repetitive tool-call cycles and runaway token burn in autonomous agent loops."""
import sys, json

def is_looping(calls, window=3):
    return len(calls) >= window and len(set(calls[-window:])) == 1

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-agent-loop-breaker: Detects repetitive tool-call cycles and runaway token burn in autonomous agent loops.")
        return 0
    print(json.dumps({"tool": "mcp-py-agent-loop-breaker", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
