import json, configparser, io, argparse

def flatten_dict(d: dict, prefix: str = "") -> dict:
    out = {}
    for k, v in d.items():
        key = f"{prefix}_{k}".upper() if prefix else str(k).upper()
        if isinstance(v, dict):
            out.update(flatten_dict(v, key))
        else:
            out[key] = v
    return out

def json_to_ini(data: dict) -> str:
    cp = configparser.ConfigParser()
    for k, v in data.items():
        if isinstance(v, dict):
            cp[k] = {sk: str(sv) for sk, sv in v.items()}
        else:
            cp.setdefault("DEFAULT", {})[k] = str(v)
    buf = io.StringIO()
    cp.write(buf)
    return buf.getvalue().strip()

def main(argv=None):
    p = argparse.ArgumentParser(description="Bridge JSON config to Env and INI")
    p.add_argument("json_str", nargs="?", default='{"server":{"host":"0.0.0.0","port":8080},"debug":true}')
    args = p.parse_args(argv)
    d = json.loads(args.json_str)
    print(json.dumps({"env": flatten_dict(d), "ini": json_to_ini(d)}, indent=2))

if __name__ == "__main__":
    main()
