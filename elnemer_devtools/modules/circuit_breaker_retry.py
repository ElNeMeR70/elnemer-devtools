import time, random, json, argparse

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 3, recovery_timeout: float = 10.0):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.state = "CLOSED"
        self.failures = 0
        self.opened_at = 0.0

    def call(self, fn, *args, now: float = None, **kwargs):
        t = time.monotonic() if now is None else float(now)
        if self.state == "OPEN":
            if t - self.opened_at >= self.recovery_timeout:
                self.state = "HALF_OPEN"
            else:
                raise RuntimeError("CircuitBreaker is OPEN")
        try:
            res = fn(*args, **kwargs)
            self.failures = 0
            self.state = "CLOSED"
            return res
        except Exception:
            self.failures += 1
            if self.failures >= self.failure_threshold or self.state == "HALF_OPEN":
                self.state = "OPEN"
                self.opened_at = t
            raise

def backoff_schedule(attempts: int = 5, base_ms: int = 100, cap_ms: int = 5000, deterministic: bool = False) -> list:
    delays = []
    for i in range(attempts):
        ceil = min(cap_ms, base_ms * (2 ** i))
        delays.append(ceil if deterministic else int(random.uniform(0, ceil)))
    return delays

def main(argv=None):
    p = argparse.ArgumentParser(description="Compute exponential backoff schedule and test circuit breaker")
    p.add_argument("--attempts", type=int, default=5)
    args = p.parse_args(argv)
    print(json.dumps({"deterministic_cap_ms": backoff_schedule(args.attempts, deterministic=True), "jittered_ms": backoff_schedule(args.attempts)}, indent=2))

if __name__ == "__main__":
    main()
