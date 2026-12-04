import json, os, argparse

def synthesize_schema(schema: dict, prop_name: str = "") -> object:
    t = schema.get("type", "object")
    if "example" in schema: return schema["example"]
    if "enum" in schema and schema["enum"]: return schema["enum"][0]
    if t == "string":
        fmt = schema.get("format", "")
        if fmt == "email" or "email" in prop_name: return "dev@elnemer-ai.com"
        if fmt == "date-time": return "2026-01-15T12:00:00Z"
        if fmt == "uuid" or prop_name.endswith("id"): return "018f4a90-1234-7000-8000-abcdef123456"
        return f"sample_{prop_name or 'text'}"
    if t == "integer": return 1
    if t == "number": return 99.95
    if t == "boolean": return True
    if t == "array": return [synthesize_schema(schema.get("items", {"type": "string"}), prop_name)]
    props = schema.get("properties", {})
    return {k: synthesize_schema(v, k) for k, v in props.items()}

def generate_mocks_from_openapi(spec: dict) -> list:
    mocks = []
    for path, methods in spec.get("paths", {}).items():
        for method, op in methods.items():
            if not isinstance(op, dict): continue
            resps = op.get("responses", {})
            ok = resps.get("200") or resps.get("201") or {}
            schema = ok.get("content", {}).get("application/json", {}).get("schema", {})
            mocks.append({"method": method.upper(), "path": path, "mock_response": synthesize_schema(schema)})
    return mocks

def main(argv=None):
    p = argparse.ArgumentParser(description="Synthesize mock responses from OpenAPI 3 JSON")
    p.add_argument("input", nargs="?", default='{"openapi":"3.0.0","paths":{"/users":{"get":{"responses":{"200":{"content":{"application/json":{"schema":{"type":"object","properties":{"user_id":{"type":"string","format":"uuid"},"email":{"type":"string","format":"email"}}}}}}}}}}}')
    args = p.parse_args(argv)
    raw = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    print(json.dumps(generate_mocks_from_openapi(json.loads(raw)), indent=2))

if __name__ == "__main__":
    main()
