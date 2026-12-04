import re, os, json, argparse

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.M)
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]+)\)")

def slugify_heading(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.strip().lower())
    return re.sub(r"[\s]+", "-", s)

def audit_markdown(md_text: str, base_dir: str = ".") -> dict:
    anchors = {slugify_heading(m.group(2)) for m in HEADING_RE.finditer(md_text)}
    issues = []
    links_checked = 0
    for m in LINK_RE.finditer(md_text):
        is_img, label, target = bool(m.group(1)), m.group(2).strip(), m.group(3).strip()
        links_checked += 1
        if not target:
            issues.append({"type": "empty_link", "label": label})
            continue
        if is_img and not label:
            issues.append({"type": "missing_alt_text", "target": target})
        if target.startswith("#"):
            if target[1:] not in anchors:
                issues.append({"type": "broken_anchor", "target": target})
        elif not target.startswith(("http://", "https://", "mailto:")):
            clean_path = target.split("#")[0]
            if clean_path and not os.path.exists(os.path.join(base_dir, clean_path)):
                issues.append({"type": "missing_local_file", "target": clean_path})
    return {"links_checked": links_checked, "anchors_found": sorted(anchors), "valid": len(issues) == 0, "issues": issues}

def main(argv=None):
    p = argparse.ArgumentParser(description="Audit Markdown links and heading anchors")
    p.add_argument("input", nargs="?", default="# Quick Start\nSee [Setup](#quick-start) and [Broken](#nope).")
    args = p.parse_args(argv)
    if os.path.exists(args.input):
        txt = open(args.input, encoding="utf-8").read()
        bdir = os.path.dirname(os.path.abspath(args.input))
    else:
        txt, bdir = args.input, "."
    print(json.dumps(audit_markdown(txt, bdir), indent=2))

if __name__ == "__main__":
    main()
