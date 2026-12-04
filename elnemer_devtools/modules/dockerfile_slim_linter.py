import re, os, json, argparse

def lint_dockerfile(content: str) -> dict:
    lines = [l.strip() for l in content.splitlines() if l.strip() and not l.strip().startswith("#")]
    findings = []
    has_user = False
    run_count = 0
    for idx, line in enumerate(lines, 1):
        up = line.upper()
        if up.startswith("FROM "):
            img = line.split()[1]
            if ":" not in img or img.endswith(":latest"):
                findings.append({"line": idx, "severity": "HIGH", "rule": "DL3007", "msg": f"Pin explicit version tag instead of '{img}'"})
            if not any(s in img.lower() for s in ("slim", "alpine", "distroless")):
                findings.append({"line": idx, "severity": "INFO", "rule": "SLIM01", "msg": "Consider -slim, -alpine, or distroless base image"})
        elif up.startswith("USER "):
            if line.split()[1].lower() not in ("root", "0"):
                has_user = True
        elif up.startswith("ADD ") and "http" not in line and ".tar" not in line:
            findings.append({"line": idx, "severity": "MEDIUM", "rule": "DL3020", "msg": "Prefer COPY over ADD for local files"})
        elif up.startswith("RUN "):
            run_count += 1
            if "apt-get install" in line and "--no-install-recommends" not in line:
                findings.append({"line": idx, "severity": "MEDIUM", "rule": "DL3015", "msg": "Use --no-install-recommends with apt-get install"})
            if "apt-get update" in line and "rm -rf /var/lib/apt/lists" not in line:
                findings.append({"line": idx, "severity": "MEDIUM", "rule": "DL3009", "msg": "Clean /var/lib/apt/lists/* in same RUN layer"})
    if not has_user:
        findings.append({"line": len(lines), "severity": "HIGH", "rule": "DL3002", "msg": "Missing non-root USER directive"})
    score = max(0, 100 - sum(20 if f["severity"] == "HIGH" else 10 if f["severity"] == "MEDIUM" else 3 for f in findings))
    return {"score": score, "layers_run": run_count, "findings": findings}

def main(argv=None):
    p = argparse.ArgumentParser(description="Lint Dockerfile for security and layer bloat")
    p.add_argument("target", nargs="?", default="FROM python:latest\nADD . /app\nRUN apt-get update && apt-get install -y curl")
    args = p.parse_args(argv)
    txt = open(args.target, encoding="utf-8").read() if os.path.exists(args.target) else args.target
    print(json.dumps(lint_dockerfile(txt), indent=2))

if __name__ == "__main__":
    main()
