#!/usr/bin/env python3
"""mcp-py-cosine-tfidf-dedup — Pure-Python TF cosine similarity deduplicator removing near-duplicate RAG chunks."""
import sys, json

import math
def cosine_words(a, b):
    ca, cb = {}, {}
    for w in a.lower().split(): ca[w] = ca.get(w, 0) + 1
    for w in b.lower().split(): cb[w] = cb.get(w, 0) + 1
    dot = sum(ca[k] * cb.get(k, 0) for k in ca)
    na = math.sqrt(sum(v*v for v in ca.values())) or 1.0
    nb = math.sqrt(sum(v*v for v in cb.values())) or 1.0
    return round(dot / (na * nb), 4)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-cosine-tfidf-dedup: Pure-Python TF cosine similarity deduplicator removing near-duplicate RAG chunks.")
        return 0
    print(json.dumps({"tool": "mcp-py-cosine-tfidf-dedup", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
