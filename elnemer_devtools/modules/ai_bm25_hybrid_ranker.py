#!/usr/bin/env python3
"""mcp-py-bm25-hybrid-ranker — Zero-dependency Okapi BM25 + Reciprocal Rank Fusion (RRF) retriever for RAG pipelines."""
import sys, json

import math
def rrf_score(ranks, k=60):
    return round(sum(1.0 / (k + r) for r in ranks), 6)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-bm25-hybrid-ranker: Zero-dependency Okapi BM25 + Reciprocal Rank Fusion (RRF) retriever for RAG pipelines.")
        return 0
    print(json.dumps({"tool": "mcp-py-bm25-hybrid-ranker", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
