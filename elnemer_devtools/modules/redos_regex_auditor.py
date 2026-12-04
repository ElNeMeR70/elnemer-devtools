import re, time, json, argparse

NESTED_QUANT_RE = re.compile(r"\((?:[^()\\]|\\.)*[+*](?:[^()\\]|\\.)*\)\s*(?:[+*]|\{\d+,)")

def audit_regex(pattern: str) -> dict:
    re.compile(pattern)
    warnings = []
    if NESTED_QUANT_RE.search(pattern):
        warnings.append("CRITICAL: Nested quantifier group (e.g., (a+)+) can trigger exponential ReDoS backtracking.")
    if re.search(r"\.\*.*\.\*", pattern):
        warnings.append("MEDIUM: Multiple greedy '.*' wildcards can cause quadratic scan behavior.")
    # Empirical micro-probe with safe short string
    t0 = time.perf_counter()
    re.search(pattern, "a" * 18 + "!")
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)
    if elapsed_ms > 25.0:
        warnings.append(f"HIGH: Slow backtracking observed ({elapsed_ms} ms on 19-char probe).")
    return {"pattern": pattern, "safe": len(warnings) == 0, "probe_ms": elapsed_ms, "warnings": warnings}

def main(argv=None):
    p = argparse.ArgumentParser(description="Audit regular expressions for ReDoS risks")
    p.add_argument("pattern", nargs="?", default=r"^([a-zA-Z0-9_]+)+$")
    args = p.parse_args(argv)
    print(json.dumps(audit_regex(args.pattern), indent=2))

if __name__ == "__main__":
    main()
