import re, json, argparse

TYPE_MAP = {"INT": "int", "INTEGER": "int", "BIGINT": "int", "REAL": "float", "FLOAT": "float", "NUMERIC": "float", "BOOL": "bool", "BOOLEAN": "bool"}

def ddl_to_models(ddl: str) -> dict:
    m = re.search(r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z_][a-zA-Z0-9_]*)\s*\((.+)\)", ddl.strip(), re.I | re.S)
    if not m: raise ValueError("No CREATE TABLE found")
    tname, body = m.group(1), m.group(2)
    cls_name = "".join(w.capitalize() for w in tname.split("_"))
    dc = ["from dataclasses import dataclass", "from typing import Optional", "", "@dataclass", f"class {cls_name}:"]
    sa = ["from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column", "", f"class {cls_name}(DeclarativeBase):", f'    __tablename__ = "{tname}"']
    for raw_col in body.split(","):
        tokens = raw_col.strip().split()
        if not tokens or tokens[0].upper() in ("PRIMARY", "FOREIGN", "CONSTRAINT", "UNIQUE", "CHECK"): continue
        cname = tokens[0].strip('"`')
        ctype = re.sub(r"\(.*\)", "", tokens[1].upper()) if len(tokens) > 1 else "TEXT"
        py_t = TYPE_MAP.get(ctype, "str")
        pk = "PRIMARY KEY" in raw_col.upper()
        dc.append(f"    {cname}: {py_t}")
        sa.append(f"    {cname}: Mapped[{py_t}] = mapped_column(primary_key={pk})")
    return {"dataclass": "\n".join(dc), "sqlalchemy2": "\n".join(sa)}

def main(argv=None):
    p = argparse.ArgumentParser(description="Convert SQL CREATE TABLE to Python ORM models")
    p.add_argument("ddl", nargs="?", default="CREATE TABLE api_keys (id INTEGER PRIMARY KEY, key_hash TEXT NOT NULL, active BOOLEAN);")
    args = p.parse_args(argv)
    print(json.dumps(ddl_to_models(args.ddl), indent=2))

if __name__ == "__main__":
    main()
