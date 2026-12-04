import re, json, argparse

COMMIT_RE = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?:\s*(?P<desc>.+)$")

def generate_release(current_version: str, commits: list) -> dict:
    maj, min_, pat = [int(x) for x in current_version.lstrip("v").split(".")]
    groups = {"Breaking Changes": [], "Features": [], "Bug Fixes": [], "Performance": [], "Other": []}
    bump = "patch"
    for raw in commits:
        line = raw.strip()
        if not line: continue
        m = COMMIT_RE.match(line)
        if not m:
            groups["Other"].append(line)
            continue
        ctype, scope, brk, desc = m.group("type"), m.group("scope"), m.group("breaking"), m.group("desc")
        formatted = f"**{scope}**: {desc}" if scope else desc
        if brk or "BREAKING CHANGE" in line:
            bump = "major"
            groups["Breaking Changes"].append(formatted)
        elif ctype == "feat":
            if bump != "major": bump = "minor"
            groups["Features"].append(formatted)
        elif ctype == "fix":
            groups["Bug Fixes"].append(formatted)
        elif ctype == "perf":
            groups["Performance"].append(formatted)
        else:
            groups["Other"].append(formatted)
    if bump == "major": next_ver = f"{maj + 1}.0.0"
    elif bump == "minor": next_ver = f"{maj}.{min_ + 1}.0"
    else: next_ver = f"{maj}.{min_}.{pat + 1}"
    md = [f"## v{next_ver}"]
    for title, items in groups.items():
        if items:
            md.append(f"\n### {title}")
            md.extend(f"- {it}" for it in items)
    return {"previous": current_version, "next_version": next_ver, "bump": bump, "markdown": "\n".join(md)}

def main(argv=None):
    p = argparse.ArgumentParser(description="Generate SemVer bump and Markdown changelog")
    p.add_argument("--current", default="1.2.3")
    p.add_argument("--commits", default="feat(api): add GraphQL batching\nfix(auth): prevent token race")
    args = p.parse_args(argv)
    res = generate_release(args.current, args.commits.splitlines())
    print(res["markdown"])

if __name__ == "__main__":
    main()
