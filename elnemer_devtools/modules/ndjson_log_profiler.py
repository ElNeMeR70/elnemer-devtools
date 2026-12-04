import json, re, os, argparse
from collections import Counter

def percentile(sorted_vals: list, pct: float) -> float:
    if not sorted_vals: return 0.0
    idx = min(len(sorted_vals) - 1, max(0, int(round((pct / 100.0) * (len(sorted_vals) - 1)))))
    return round(float(sorted_vals[idx]), 2)

def analyze_ndjson(raw: str) -> dict:
    levels = Counter()
    errors = Counter()
    latencies = []
    for line in raw.splitlines():
        line = line.strip()
        if not line: continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        lvl = str(obj.get("level", obj.get("severity", "INFO"))).upper()
        levels[lvl] += 1
        if "latency_ms" in obj:
            latencies.append(float(obj["latency_ms"]))
        if lvl in ("ERROR", "FATAL", "CRITICAL"):
            msg = re.sub(r"\b\d+\b", "<N>", str(obj.get("msg", obj.get("message", "unknown"))))
            errors[msg] += 1
    latencies.sort()
    return {
        "total_events": sum(levels.values()),
        "levels": dict(levels),
        "latency_ms": {"p50": percentile(latencies, 50), "p95": percentile(latencies, 95), "p99": percentile(latencies, 99)},
        "top_errors": [{"pattern": k, "count": v} for k, v in errors.most_common(5)],
    }

def main(argv=None):
    p = argparse.ArgumentParser(description="Analyze structured NDJSON logs")
    p.add_argument("input", nargs="?", default='{"level":"info","latency_ms":12}\n{"level":"error","msg":"Timeout on shard 4","latency_ms":940}')
    args = p.parse_args(argv)
    txt = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    print(json.dumps(analyze_ndjson(txt), indent=2))

if __name__ == "__main__":
    main()
