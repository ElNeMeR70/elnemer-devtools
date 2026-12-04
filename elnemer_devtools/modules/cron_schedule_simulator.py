import json, argparse
from datetime import datetime, timedelta

def _parse_field(expr: str, lo: int, hi: int) -> set:
    res = set()
    for part in expr.split(","):
        step = 1
        if "/" in part:
            part, s = part.split("/", 1)
            step = int(s)
        if part == "*":
            start, end = lo, hi
        elif "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
        else:
            start = end = int(part)
        if start < lo or end > hi or start > end:
            raise ValueError(f"Out of bounds: {expr} ({lo}-{hi})")
        res.update(range(start, end + 1, step))
    return res

def next_cron_runs(cron_expr: str, count: int = 5, start_dt: datetime = None) -> list:
    fields = cron_expr.strip().split()
    if len(fields) != 5:
        raise ValueError("Expected 5-field cron: min hour dom month dow")
    mins = _parse_field(fields[0], 0, 59)
    hours = _parse_field(fields[1], 0, 23)
    doms = _parse_field(fields[2], 1, 31)
    months = _parse_field(fields[3], 1, 12)
    dows = _parse_field(fields[4], 0, 6)
    cur = (start_dt or datetime(2026, 1, 1, 0, 0)).replace(second=0, microsecond=0) + timedelta(minutes=1)
    runs = []
    steps = 0
    while len(runs) < count and steps < 525600:
        cron_dow = (cur.weekday() + 1) % 7
        if cur.month in months and cur.day in doms and cron_dow in dows and cur.hour in hours and cur.minute in mins:
            runs.append(cur.strftime("%Y-%m-%d %H:%M"))
        cur += timedelta(minutes=1)
        steps += 1
    return runs

def main(argv=None):
    p = argparse.ArgumentParser(description="Simulate next cron execution timestamps")
    p.add_argument("expr", nargs="?", default="*/15 9-17 * * 1-5")
    p.add_argument("-n", type=int, default=5)
    args = p.parse_args(argv)
    print(json.dumps({"expression": args.expr, "next_runs": next_cron_runs(args.expr, args.n)}, indent=2))

if __name__ == "__main__":
    main()
