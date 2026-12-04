import re, json, argparse

def parse_ver(v: str) -> tuple:
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)", v.strip())
    if not m: raise ValueError(f"Invalid SemVer: {v}")
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))

def satisfies(version: str, constraint: str) -> bool:
    ver = parse_ver(version)
    for tok in constraint.replace(",", " ").split():
        tok = tok.strip()
        if not tok or tok == "*": continue
        if tok.startswith("^"):
            base = parse_ver(tok[1:])
            upper = (base[0] + 1, 0, 0) if base[0] > 0 else (0, base[1] + 1, 0)
            if not (base <= ver < upper): return False
        elif tok.startswith("~"):
            base = parse_ver(tok[1:])
            if not (base <= ver < (base[0], base[1] + 1, 0)): return False
        elif tok.startswith(">="):
            if not (ver >= parse_ver(tok[2:])): return False
        elif tok.startswith("<="):
            if not (ver <= parse_ver(tok[2:])): return False
        elif tok.startswith(">"):
            if not (ver > parse_ver(tok[1:])): return False
        elif tok.startswith("<"):
            if not (ver < parse_ver(tok[1:])): return False
        elif tok.startswith("="):
            if ver != parse_ver(tok[1:]): return False
        else:
            if ver != parse_ver(tok): return False
    return True

def resolve_best(candidates: list, constraints: list) -> str:
    valid = [c for c in candidates if all(satisfies(c, con) for con in constraints)]
    return sorted(valid, key=parse_ver)[-1] if valid else None

def main(argv=None):
    p = argparse.ArgumentParser(description="Resolve SemVer candidates against multiple constraints")
    p.add_argument("--candidates", default="1.0.0,1.2.4,1.5.0,2.0.0")
    p.add_argument("--constraints", default="^1.2.0;<1.5.0")
    args = p.parse_args(argv)
    cands = [x.strip() for x in args.candidates.split(",")]
    cons = [x.strip() for x in args.constraints.split(";")]
    print(json.dumps({"best_match": resolve_best(cands, cons), "candidates": cands, "constraints": cons}, indent=2))

if __name__ == "__main__":
    main()
