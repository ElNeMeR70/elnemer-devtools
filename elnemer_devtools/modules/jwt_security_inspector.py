import base64, json, hmac, hashlib, time, argparse

def _b64url_decode(s: str) -> bytes:
    rem = len(s) % 4
    if rem: s += "=" * (4 - rem)
    return base64.urlsafe_b64decode(s.encode("ascii"))

def _b64url_encode(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).decode("ascii").rstrip("=")

def create_hs256_jwt(payload: dict, secret: str) -> str:
    h = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    p = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode())
    sig = _b64url_encode(hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest())
    return f"{h}.{p}.{sig}"

def inspect_jwt(token: str, secret: str = None) -> dict:
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT structure: expected 3 dot-separated parts")
    header = json.loads(_b64url_decode(parts[0]).decode("utf-8"))
    claims = json.loads(_b64url_decode(parts[1]).decode("utf-8"))
    warnings = []
    alg = str(header.get("alg", "")).upper()
    if alg in ("NONE", ""):
        warnings.append("CRITICAL: alg=none signature bypass risk")
    now = int(time.time())
    expired = False
    if "exp" not in claims:
        warnings.append("MEDIUM: Missing 'exp' expiration claim")
    elif int(claims["exp"]) < now:
        expired = True
        warnings.append("EXPIRED: Token expiration timestamp is in the past")
    sig_valid = None
    if secret is not None and alg == "HS256":
        expected = _b64url_encode(hmac.new(secret.encode(), f"{parts[0]}.{parts[1]}".encode(), hashlib.sha256).digest())
        sig_valid = hmac.compare_digest(expected, parts[2])
        if len(secret) < 16:
            warnings.append("HIGH: Weak HS256 secret (<16 chars)")
    return {"header": header, "claims": claims, "expired": expired, "signature_valid": sig_valid, "warnings": warnings}

def main(argv=None):
    p = argparse.ArgumentParser(description="Inspect and audit JWT tokens offline")
    p.add_argument("token", nargs="?", default="")
    p.add_argument("--secret", default=None)
    args = p.parse_args(argv)
    tok = args.token or create_hs256_jwt({"sub": "usr_1", "role": "admin", "exp": int(time.time()) + 3600}, "super-strong-secret-key-2026")
    print(json.dumps(inspect_jwt(tok, args.secret), indent=2))

if __name__ == "__main__":
    main()
