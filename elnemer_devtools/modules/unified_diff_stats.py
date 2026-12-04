import re, json, argparse

SENSITIVE_RE = re.compile(r"(auth|security|crypto|migration|billing|secret|permission)", re.I)

def analyze_patch(patch_text: str) -> dict:
    files = []
    cur = None
    for line in patch_text.splitlines():
        if line.startswith("+++ b/"):
            path = line[6:].strip()
            cur = {"path": path, "added": 0, "removed": 0, "sensitive": bool(SENSITIVE_RE.search(path))}
            files.append(cur)
        elif cur is not None:
            if line.startswith("+") and not line.startswith("+++"):
                cur["added"] += 1
            elif line.startswith("-") and not line.startswith("---"):
                cur["removed"] += 1
    total_add = sum(f["added"] for f in files)
    total_rem = sum(f["removed"] for f in files)
    sens_count = sum(1 for f in files if f["sensitive"])
    risk = "HIGH" if (sens_count > 0 or total_add + total_rem > 400) else "MEDIUM" if total_add + total_rem > 100 else "LOW"
    return {"files_changed": len(files), "insertions": total_add, "deletions": total_rem, "sensitive_files": sens_count, "review_risk": risk, "files": files}

def main(argv=None):
    p = argparse.ArgumentParser(description="Analyze unified git diff churn and review risk")
    p.add_argument("patch", nargs="?", default="--- a/src/auth.py\n+++ b/src/auth.py\n@@ -1,2 +1,3 @@\n-allow_all = True\n+allow_all = False\n+verify_jwt = True")
    args = p.parse_args(argv)
    print(json.dumps(analyze_patch(args.patch), indent=2))

if __name__ == "__main__":
    main()
