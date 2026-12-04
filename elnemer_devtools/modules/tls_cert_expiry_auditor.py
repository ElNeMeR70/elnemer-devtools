import ssl, socket, json, argparse
from datetime import datetime, timezone

def evaluate_cert_dict(cert: dict, now_utc: datetime = None) -> dict:
    now = now_utc or datetime.now(timezone.utc)
    not_after_str = cert.get("notAfter", "")
    exp_dt = datetime.strptime(not_after_str, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days_left = (exp_dt - now).days
    sans = [val for typ, val in cert.get("subjectAltName", []) if typ == "DNS"]
    status = "CRITICAL" if days_left <= 7 else "WARNING" if days_left <= 30 else "HEALTHY"
    return {"status": status, "days_remaining": days_left, "expires_at": exp_dt.isoformat(), "san_domains": sans}

def check_host_tls(host: str, port: int = 443, timeout: float = 5.0) -> dict:
    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=timeout) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as ssock:
            info = evaluate_cert_dict(ssock.getpeercert())
            info["tls_version"] = ssock.version()
            return info

def main(argv=None):
    p = argparse.ArgumentParser(description="Inspect TLS certificate expiry")
    p.add_argument("--sample", action="store_true", default=True)
    args = p.parse_args(argv)
    sample_cert = {"notAfter": "Dec 31 23:59:59 2027 GMT", "subjectAltName": [("DNS", "elnemer-ai.com"), ("DNS", "*.elnemer-ai.com")]}
    print(json.dumps(evaluate_cert_dict(sample_cert, datetime(2026, 12, 1, tzinfo=timezone.utc)), indent=2))

if __name__ == "__main__":
    main()
