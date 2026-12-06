#!/usr/bin/env python3
"""mcp-py-sqlite-fts5-memory — In-memory SQLite FTS5 BM25 episodic memory store for autonomous AI agents."""
import sys, json

import sqlite3
def search_notes(notes, query):
    con = sqlite3.connect(':memory:')
    con.execute('CREATE VIRTUAL TABLE mem USING fts5(body)')
    con.executemany('INSERT INTO mem(body) VALUES (?)', [(n,) for n in notes])
    return [r[0] for r in con.execute('SELECT body FROM mem WHERE mem MATCH ? ORDER BY rank', (query,))]

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-sqlite-fts5-memory: In-memory SQLite FTS5 BM25 episodic memory store for autonomous AI agents.")
        return 0
    print(json.dumps({"tool": "mcp-py-sqlite-fts5-memory", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
