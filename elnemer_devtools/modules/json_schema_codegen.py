import json, re, sys, argparse

def _pascal(name: str) -> str:
    parts = re.split(r"[^a-zA-Z0-9]+", name.strip())
    return "".join(p.capitalize() for p in parts if p) or "RootModel"

def infer_types(data, root_name="RootPayload"):
    root = _pascal(root_name)
    if not isinstance(data, dict):
        data = {"items": data}
    py_lines = ["from pydantic import BaseModel", "from typing import Any, List, Optional", "", f"class {root}(BaseModel):"]
    ts_lines = [f"export interface {root} {{"]
    zod_lines = ["import { z } from 'zod';", "", f"export const {root}Schema = z.object({{"]
    go_lines = [f"type {root} struct {{"]
    for k, v in data.items():
        safe_k = re.sub(r"[^a-zA-Z0-9_]", "_", k) or "field"
        go_k = _pascal(safe_k)
        if isinstance(v, bool):
            py_t, ts_t, zod_t, go_t = "bool", "boolean", "z.boolean()", "bool"
        elif isinstance(v, int):
            py_t, ts_t, zod_t, go_t = "int", "number", "z.number().int()", "int64"
        elif isinstance(v, float):
            py_t, ts_t, zod_t, go_t = "float", "number", "z.number()", "float64"
        elif isinstance(v, str):
            py_t, ts_t, zod_t, go_t = "str", "string", "z.string()", "string"
        elif isinstance(v, list):
            py_t, ts_t, zod_t, go_t = "List[Any]", "unknown[]", "z.array(z.unknown())", "[]any"
        elif isinstance(v, dict):
            py_t, ts_t, zod_t, go_t = "dict[str, Any]", "Record<string, unknown>", "z.record(z.unknown())", "map[string]any"
        else:
            py_t, ts_t, zod_t, go_t = "Optional[Any] = None", "unknown | null", "z.unknown().nullable()", "any"
        py_lines.append(f"    {safe_k}: {py_t}")
        ts_lines.append(f"  {safe_k}: {ts_t};")
        zod_lines.append(f"  {safe_k}: {zod_t},")
        go_lines.append(f'\t{go_k} {go_t} `json:"{k}"`')
    if len(data) == 0:
        py_lines.append("    pass")
    ts_lines.append("}")
    zod_lines.append("});")
    go_lines.append("}")
    return {"pydantic": "\n".join(py_lines), "typescript": "\n".join(ts_lines), "zod": "\n".join(zod_lines), "go": "\n".join(go_lines)}

def main(argv=None):
    p = argparse.ArgumentParser(description="Generate Pydantic/TS/Zod/Go types from JSON")
    p.add_argument("input", nargs="?", default='{"id": 1, "name": "ElNeMeR", "active": true, "tags": ["ai"]}', help="JSON string or file path")
    p.add_argument("--target", choices=["all", "pydantic", "typescript", "zod", "go"], default="all")
    p.add_argument("--name", default="ApiPayload")
    args = p.parse_args(argv)
    raw = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    res = infer_types(json.loads(raw), args.name)
    print(json.dumps(res, indent=2) if args.target == "all" else res[args.target])
import os
if __name__ == "__main__":
    main()
