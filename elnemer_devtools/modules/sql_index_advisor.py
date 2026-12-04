import re, json, argparse

def analyze_sql(sql: str) -> dict:
    q = " ".join(sql.strip().split())
    issues = []
    if re.search(r"SELECT\s+\*", q, re.I):
        issues.append("Avoid SELECT *: project explicit columns to enable covering indexes.")
    if re.search(r"LIKE\s+'%[^']+", q, re.I):
        issues.append("Leading wildcard LIKE '%...' prevents B-Tree index usage; consider trigram/GIN index.")
    if re.search(r"WHERE\s+(?:LOWER|UPPER|DATE|YEAR)\s*\(", q, re.I):
        issues.append("Function wrapping indexed column in WHERE makes predicate non-SARGable.")
    if re.search(r"SELECT\b", q, re.I) and not re.search(r"\bLIMIT\b", q, re.I) and not re.search(r"\bCOUNT\s*\(", q, re.I):
        issues.append("Unbounded SELECT without LIMIT may cause memory pressure on large tables.")
    m_table = re.search(r"FROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", q, re.I)
    table = m_table.group(1) if m_table else None
    where_cols = re.findall(r"(?:WHERE|AND)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*(?:=|>|<|>=|<=|IN)", q, re.I)
    order_cols = re.findall(r"ORDER\s+BY\s+([a-zA-Z_][a-zA-Z0-9_]*)", q, re.I)
    idx_cols = []
    for c in where_cols + order_cols:
        if c.lower() not in ("and", "or", "not") and c not in idx_cols:
            idx_cols.append(c)
    suggested_index = None
    if table and idx_cols:
        idx_name = f"idx_{table}_{'_'.join(idx_cols[:3])}".lower()
        suggested_index = f"CREATE INDEX CONCURRENTLY {idx_name} ON {table} ({', '.join(idx_cols)});"
    return {"table": table, "filter_columns": where_cols, "order_columns": order_cols, "issues": issues, "suggested_index": suggested_index}

def main(argv=None):
    p = argparse.ArgumentParser(description="Analyze SQL query performance and recommend indexes")
    p.add_argument("sql", nargs="?", default="SELECT * FROM orders WHERE user_id = 5 AND status = 'paid' ORDER BY created_at DESC")
    args = p.parse_args(argv)
    print(json.dumps(analyze_sql(args.sql), indent=2))

if __name__ == "__main__":
    main()
