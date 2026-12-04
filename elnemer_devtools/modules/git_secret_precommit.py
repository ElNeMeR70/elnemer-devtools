import re, json, argparse

RULES = [
    ("Database URL Password", re.compile(r"(?:postgres|mysql|mongodb|redis)://[^:\s]+:[^@\s]+@")),
    ("GitHub PAT", re.compile(r"gh[pousr]_[A-Za-z0-9_]{30,}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Slack Token", re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}")),
    ("Generic Bearer/API Secret", re.compile(r"(?i)(?:api_key|secret_key|access_token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]")),
]

def scan_diff(diff_text: str) -> dict:
    hits = []
    for idx, line in enumerate(diff_text.splitlines(), 1):
        if line.startswith("---") or line.startswith("+++") or line.startswith("-"):
            continue
        for name, rx in RULES:
            if rx.search(line):
                hits.append({"line": idx, "rule": name})
    return {"clean": len(hits) == 0, "findings": hits}

def main(argv=None):
    p = argparse.ArgumentParser(description="Scan git diff for leaked credentials")
    p.add_argument("diff", nargs="?", default="+DATABASE_URL=postgres://admin:s3cr3t@prod.db:5432/main")
    args = p.parse_args(argv)
    print(json.dumps(scan_diff(args.diff), indent=2))

if __name__ == "__main__":
    main()
