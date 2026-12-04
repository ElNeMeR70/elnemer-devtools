import json, urllib.request, argparse

def grade_headers(headers: dict) -> dict:
    h = {k.lower(): str(v) for k, v in headers.items()}
    score = 100
    missing = []
    checks = [
        ("strict-transport-security", 20, "Missing HSTS header"),
        ("content-security-policy", 25, "Missing Content-Security-Policy (CSP)"),
        ("x-content-type-options", 15, "Missing X-Content-Type-Options: nosniff"),
        ("x-frame-options", 15, "Missing X-Frame-Options"),
        ("referrer-policy", 10, "Missing Referrer-Policy"),
    ]
    for key, penalty, msg in checks:
        if key not in h:
            if key == "x-frame-options" and "frame-ancestors" in h.get("content-security-policy", ""):
                continue
            score -= penalty
            missing.append(msg)
    cors_origin = h.get("access-control-allow-origin", "")
    cors_cred = h.get("access-control-allow-credentials", "").lower()
    if cors_origin == "*" and cors_cred == "true":
        score -= 30
        missing.append("CRITICAL: CORS wildcard '*' combined with Allow-Credentials: true")
    score = max(0, score)
    grade = "A+" if score >= 95 else "A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D" if score >= 40 else "F"
    return {"score": score, "grade": grade, "issues": missing}

def main(argv=None):
    p = argparse.ArgumentParser(description="Grade HTTP security headers")
    p.add_argument("--headers-json", default='{"Strict-Transport-Security":"max-age=63072000","Content-Security-Policy":"default-src self","X-Content-Type-Options":"nosniff","X-Frame-Options":"DENY","Referrer-Policy":"strict-origin"}')
    args = p.parse_args(argv)
    print(json.dumps(grade_headers(json.loads(args.headers_json)), indent=2))

if __name__ == "__main__":
    main()
