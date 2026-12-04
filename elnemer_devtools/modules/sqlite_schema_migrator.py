import sqlite3, json, argparse

def _introspect(ddl: str) -> dict:
    conn = sqlite3.connect(":memory:")
    conn.executescript(ddl)
    tables = {}
    for (tname,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"):
        cols = {}
        for cid, name, ctype, notnull, dflt, pk in conn.execute(f"PRAGMA table_info('{tname}')"):
            cols[name] = {"type": ctype or "TEXT", "notnull": bool(notnull), "default": dflt, "pk": bool(pk)}
        tables[tname] = cols
    conn.close()
    return tables

def diff_schemas(old_ddl: str, new_ddl: str) -> dict:
    old_s, new_s = _introspect(old_ddl), _introspect(new_ddl)
    up_sql, down_sql = [], []
    for t, cols in new_s.items():
        if t not in old_s:
            col_defs = [f"{c} {m['type']}" + (" PRIMARY KEY" if m["pk"] else "") + (" NOT NULL" if m["notnull"] else "") for c, m in cols.items()]
            up_sql.append(f"CREATE TABLE {t} ({', '.join(col_defs)});")
            down_sql.append(f"DROP TABLE IF EXISTS {t};")
        else:
            for c, m in cols.items():
                if c not in old_s[t]:
                    default_clause = f" DEFAULT {m['default']}" if m["default"] is not None else (" DEFAULT ''" if m["notnull"] else "")
                    up_sql.append(f"ALTER TABLE {t} ADD COLUMN {c} {m['type']}{default_clause};")
    for t in old_s:
        if t not in new_s:
            up_sql.append(f"DROP TABLE IF EXISTS {t};")
    return {"up_migrations": up_sql, "down_migrations": down_sql}

def main(argv=None):
    p = argparse.ArgumentParser(description="Diff two SQLite DDL schemas and emit SQL migrations")
    p.add_argument("--old", default="CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);")
    p.add_argument("--new", default="CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT); CREATE TABLE posts (id INTEGER PRIMARY KEY, title TEXT);")
    args = p.parse_args(argv)
    print(json.dumps(diff_schemas(args.old, args.new), indent=2))

if __name__ == "__main__":
    main()
