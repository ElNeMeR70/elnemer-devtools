import csv, io, os, json, statistics, argparse

def profile_csv(csv_text: str) -> dict:
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    rows = list(reader)
    cols = {}
    for field in (reader.fieldnames or []):
        vals = [r.get(field, "") for r in rows]
        non_empty = [v for v in vals if v not in ("", None, "NULL", "null")]
        nums = []
        for v in non_empty:
            try: nums.append(float(v))
            except ValueError: pass
        is_num = len(non_empty) > 0 and len(nums) == len(non_empty)
        info = {"null_count": len(vals) - len(non_empty), "unique_count": len(set(non_empty)), "inferred_type": "NUMERIC" if is_num else "TEXT"}
        if is_num:
            info.update({"min": min(nums), "max": max(nums), "mean": round(statistics.mean(nums), 3), "median": round(statistics.median(nums), 3)})
        cols[field] = info
    return {"row_count": len(rows), "columns": cols}

def main(argv=None):
    p = argparse.ArgumentParser(description="Profile CSV file columns and statistics")
    p.add_argument("input", nargs="?", default="id,score,city\n1,95.5,Cairo\n2,88.0,Alex\n3,,Cairo")
    args = p.parse_args(argv)
    txt = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    print(json.dumps(profile_csv(txt), indent=2))

if __name__ == "__main__":
    main()
