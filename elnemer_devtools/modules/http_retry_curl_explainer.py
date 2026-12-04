import shlex, json, argparse

def parse_curl(cmd: str) -> dict:
    tokens = shlex.split(cmd.replace("\\\n", " "))
    method, url, headers, body = "GET", "", {}, None
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if t == "curl":
            pass
        elif t in ("-X", "--request") and i + 1 < len(tokens):
            method = tokens[i + 1].upper(); i += 1
        elif t in ("-H", "--header") and i + 1 < len(tokens):
            if ":" in tokens[i + 1]:
                k, v = tokens[i + 1].split(":", 1)
                headers[k.strip()] = v.strip()
            i += 1
        elif t in ("-d", "--data", "--data-raw", "--data-binary") and i + 1 < len(tokens):
            body = tokens[i + 1]
            if method == "GET": method = "POST"
            i += 1
        elif not t.startswith("-") and not url:
            url = t
        i += 1
    py_code = f"import httpx\nresp = httpx.request({method!r}, {url!r}, headers={headers!r}" + (f", content={body!r})" if body else ")")
    js_opts = {"method": method, "headers": headers}
    if body: js_opts["body"] = body
    js_code = f"const resp = await fetch({json.dumps(url)}, {json.dumps(js_opts, indent=2)});"
    return {"method": method, "url": url, "headers": headers, "body": body, "python_httpx": py_code, "javascript_fetch": js_code}

def main(argv=None):
    p = argparse.ArgumentParser(description="Translate cURL command to Python httpx and JS fetch")
    p.add_argument("cmd", nargs="?", default='curl -X POST https://api.example.com/v1/chat -H "Authorization: Bearer tok" -d "{\"msg\":\"hi\"}"')
    args = p.parse_args(argv)
    print(json.dumps(parse_curl(args.cmd), indent=2))

if __name__ == "__main__":
    main()
