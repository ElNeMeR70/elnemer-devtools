#!/usr/bin/env python3
"""mcp-py-token-budget-packer — Greedy value-per-token knapsack packer fitting highest-ranked files into an LLM budget."""
import sys, json

def pack_files(items, budget):
    picked, used = [], 0
    for name, tokens, score in sorted(items, key=lambda x: x[2] / max(1, x[1]), reverse=True):
        if used + tokens <= budget:
            picked.append(name); used += tokens
    return {'selected': picked, 'tokens_used': used}

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-token-budget-packer: Greedy value-per-token knapsack packer fitting highest-ranked files into an LLM budget.")
        return 0
    print(json.dumps({"tool": "mcp-py-token-budget-packer", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
