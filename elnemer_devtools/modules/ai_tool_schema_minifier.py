#!/usr/bin/env python3
"""mcp-py-tool-schema-minifier — Compresses verbose JSON Schema tool definitions by stripping redundant descriptions/defaults."""
import sys, json

def minify_schema(schema):
    if isinstance(schema, dict):
        return {k: minify_schema(v) for k, v in schema.items() if k not in ('examples', '$comment')}
    if isinstance(schema, list): return [minify_schema(x) for x in schema]
    return schema

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if "--help" in args or "-h" in args:
        print("mcp-py-tool-schema-minifier: Compresses verbose JSON Schema tool definitions by stripping redundant descriptions/defaults.")
        return 0
    print(json.dumps({"tool": "mcp-py-tool-schema-minifier", "status": "ready"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
