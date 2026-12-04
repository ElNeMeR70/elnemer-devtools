import re, json, argparse

def analyze_graphql_query(query: str, max_depth: int = 6, max_aliases: int = 10) -> dict:
    cleaned = re.sub(r"#.*", "", query)
    depth = 0
    peak_depth = 0
    for ch in cleaned:
        if ch == "{":
            depth += 1
            peak_depth = max(peak_depth, depth)
        elif ch == "}":
            depth = max(0, depth - 1)
    aliases = re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*:\s*[A-Za-z_]", cleaned)
    introspection = "__schema" in cleaned or "__type" in cleaned
    fields = re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", cleaned)
    complexity = peak_depth * 3 + len(aliases) * 5 + len(fields)
    violations = []
    if peak_depth > max_depth:
        violations.append(f"Query depth {peak_depth} exceeds max_depth {max_depth}")
    if len(aliases) > max_aliases:
        violations.append(f"Alias count {len(aliases)} exceeds max_aliases {max_aliases}")
    if introspection:
        violations.append("Introspection query detected (__schema/__type)")
    return {"allowed": len(violations) == 0, "max_nesting_depth": peak_depth, "alias_count": len(aliases), "estimated_cost": complexity, "violations": violations}

def main(argv=None):
    p = argparse.ArgumentParser(description="Audit GraphQL query depth and alias amplification")
    p.add_argument("query", nargs="?", default="query { user { posts { comments { author { name } } } } }")
    p.add_argument("--max-depth", type=int, default=5)
    args = p.parse_args(argv)
    print(json.dumps(analyze_graphql_query(args.query, args.max_depth), indent=2))

if __name__ == "__main__":
    main()
