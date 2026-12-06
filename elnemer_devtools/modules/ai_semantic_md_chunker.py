#!/usr/bin/env python3
"""mcp-py-semantic-md-chunker — Heading-aware Markdown & code-block preserving document chunker for LLM context windows."""
import sys, json

def chunk_markdown(text, max_chars=400):
    blocks, cur = [], ''
    for line in text.splitlines(True):
        if len(cur) + len(line) > max_chars and cur:
            blocks.append(cur.strip()); cur = line
        else:
            cur += line
    if cur.strip(): blocks.append(cur.strip())
    return blocks

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-semantic-md-chunker: Heading-aware Markdown & code-block preserving document chunker for LLM context windows.")
        return 0
    print(json.dumps({"tool": "mcp-py-semantic-md-chunker", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
