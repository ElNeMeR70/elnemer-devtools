import time, threading, json, argparse

class TokenBucketLimiter:
    def __init__(self, capacity: int, refill_per_sec: float):
        self.capacity = float(capacity)
        self.refill_per_sec = float(refill_per_sec)
        self._buckets = {}
        self._lock = threading.Lock()

    def allow(self, key: str, cost: float = 1.0, now: float = None) -> dict:
        t = time.monotonic() if now is None else float(now)
        with self._lock:
            tokens, last_t = self._buckets.get(key, (self.capacity, t))
            tokens = min(self.capacity, tokens + (t - last_t) * self.refill_per_sec)
            if tokens >= cost:
                tokens -= cost
                self._buckets[key] = (tokens, t)
                return {"allowed": True, "remaining": int(tokens), "retry_after_sec": 0.0}
            self._buckets[key] = (tokens, t)
            wait = round((cost - tokens) / self.refill_per_sec, 3)
            return {"allowed": False, "remaining": int(tokens), "retry_after_sec": wait}

def main(argv=None):
    p = argparse.ArgumentParser(description="Simulate Token Bucket API rate limiting")
    p.add_argument("--capacity", type=int, default=3)
    p.add_argument("--rate", type=float, default=1.0)
    args = p.parse_args(argv)
    lim = TokenBucketLimiter(args.capacity, args.rate)
    results = [lim.allow("ip:127.0.0.1", now=0.0) for _ in range(4)]
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
