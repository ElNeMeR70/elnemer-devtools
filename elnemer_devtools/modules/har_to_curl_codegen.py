import json, os, shlex, argparse

def har_to_commands(har_json: dict, strip_cookies: bool = True) -> list:
    entries = har_json.get("log", {}).get("entries", [])
    results = []
    for e in entries:
        req = e.get("request", {})
        method = req.get("method", "GET").upper()
        url = req.get("url", "")
        parts = ["curl", "-X", method, shlex.quote(url)]
        for h in req.get("headers", []):
            name, val = h.get("name", ""), h.get("value", "")
            if name.startswith(":"): continue
            if strip_cookies and name.lower() == "cookie": continue
            parts.extend(["-H", shlex.quote(f"{name}: {val}")])
        post = req.get("postData", {}).get("text")
        if post:
            parts.extend(["--data-raw", shlex.quote(post)])
        results.append({"method": method, "url": url, "curl": " ".join(parts)})
    return results

def main(argv=None):
    p = argparse.ArgumentParser(description="Convert HAR capture to cURL commands")
    p.add_argument("input", nargs="?", default='{"log":{"entries":[{"request":{"method":"POST","url":"https://api.example.com/v1/items","headers":[{"name":"Content-Type","value":"application/json"}],"postData":{"text":"{\"ok\":true}"}}}]}}')
    args = p.parse_args(argv)
    raw = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    print(json.dumps(har_to_commands(json.loads(raw)), indent=2))

if __name__ == "__main__":
    main()
