import os, re, math, json, argparse

SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GitHub Token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{30,}")),
    ("Stripe Live Key", re.compile(r"sk_live_[0-9a-zA-Z]{24,}")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA|EC|OPENSSH) PRIVATE KEY-----")),
]

def shannon_entropy(s: str) -> float:
    if not s: return 0.0
    freq = {ch: s.count(ch) / len(s) for ch in set(s)}
    return -sum(p * math.log2(p) for p in freq.values())

def parse_env(text: str) -> dict:
    env = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env

def audit_env(env_text: str, example_text: str = "") -> dict:
    actual = parse_env(env_text)
    expected = parse_env(example_text) if example_text else {}
    missing = sorted(set(expected.keys()) - set(actual.keys()))
    extra = sorted(set(actual.keys()) - set(expected.keys())) if expected else []
    leaks = []
    for k, v in actual.items():
        for label, pat in SECRET_PATTERNS:
            if pat.search(v):
                leaks.append({"key": k, "reason": label})
        if len(v) >= 24 and shannon_entropy(v) > 4.1 and any(w in k.upper() for w in ("SECRET", "KEY", "TOKEN", "PASS")):
            leaks.append({"key": k, "reason": "High-entropy credential"})
    return {"valid": len(missing) == 0, "total_keys": len(actual), "missing_keys": missing, "extra_keys": extra, "sensitive_keys": leaks}

def main(argv=None):
    p = argparse.ArgumentParser(description="Audit .env files and detect exposed secrets")
    p.add_argument("--env", default="PORT=8080\nDATABASE_URL=postgres://localhost/db")
    p.add_argument("--example", default="PORT=8080\nDATABASE_URL=\nREDIS_URL=")
    args = p.parse_args(argv)
    e_txt = open(args.env, encoding="utf-8").read() if os.path.exists(args.env) else args.env
    x_txt = open(args.example, encoding="utf-8").read() if os.path.exists(args.example) else args.example
    print(json.dumps(audit_env(e_txt, x_txt), indent=2))

if __name__ == "__main__":
    main()
