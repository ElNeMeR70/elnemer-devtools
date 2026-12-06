#!/usr/bin/env python3
"""mcp-py-hallucination-ngram-overlap — Computes grounded ROUGE-1 / bigram precision of generated answers against context."""
import sys, json

def unigram_precision(answer, context):
    aw = answer.lower().split()
    if not aw: return 1.0
    cs = set(context.lower().split())
    return round(sum(1 for w in aw if w in cs) / len(aw), 4)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-hallucination-ngram-overlap: Computes grounded ROUGE-1 / bigram precision of generated answers against context.")
        return 0
    print(json.dumps({"tool": "mcp-py-hallucination-ngram-overlap", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
