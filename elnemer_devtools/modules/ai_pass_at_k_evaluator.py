#!/usr/bin/env python3
"""mcp-py-pass-at-k-evaluator — Unbiased Chen et al. pass@k estimator for coding agent benchmark suites."""
import sys, json

import math
def pass_at_k(n, c, k):
    if n - c < k: return 1.0
    return round(1.0 - math.comb(n - c, k) / math.comb(n, k), 6)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-pass-at-k-evaluator: Unbiased Chen et al. pass@k estimator for coding agent benchmark suites.")
        return 0
    print(json.dumps({"tool": "mcp-py-pass-at-k-evaluator", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
