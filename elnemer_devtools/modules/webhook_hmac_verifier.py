import hmac, hashlib, time, json, argparse

def sign_webhook(payload: str, secret: str, timestamp: int = None) -> str:
    ts = int(time.time()) if timestamp is None else int(timestamp)
    digest = hmac.new(secret.encode("utf-8"), f"{ts}.{payload}".encode("utf-8"), hashlib.sha256).hexdigest()
    return f"t={ts},v1={digest}"

def verify_webhook(payload: str, signature_header: str, secret: str, tolerance_sec: int = 300, now: int = None) -> dict:
    parts = dict(item.split("=", 1) for item in signature_header.split(",") if "=" in item)
    if "t" not in parts or "v1" not in parts:
        return {"valid": False, "reason": "Malformed signature header"}
    ts = int(parts["t"])
    cur = int(time.time()) if now is None else int(now)
    if abs(cur - ts) > tolerance_sec:
        return {"valid": False, "reason": "Timestamp outside replay tolerance window"}
    expected = hmac.new(secret.encode("utf-8"), f"{ts}.{payload}".encode("utf-8"), hashlib.sha256).hexdigest()
    ok = hmac.compare_digest(expected, parts["v1"])
    return {"valid": ok, "reason": "OK" if ok else "Signature mismatch", "timestamp": ts}

def main(argv=None):
    p = argparse.ArgumentParser(description="Sign and verify HMAC-SHA256 webhook payloads")
    p.add_argument("--payload", default='{"event":"invoice.paid","amount":4900}')
    p.add_argument("--secret", default="whsec_test_secret")
    args = p.parse_args(argv)
    hdr = sign_webhook(args.payload, args.secret)
    print(json.dumps({"header": hdr, "verification": verify_webhook(args.payload, hdr, args.secret)}, indent=2))

if __name__ == "__main__":
    main()
