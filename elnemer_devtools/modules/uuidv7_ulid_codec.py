import os, time, json, argparse

CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"

def uuid_v7(ts_ms: int = None) -> str:
    ms = int(time.time() * 1000) if ts_ms is None else int(ts_ms)
    rand = int.from_bytes(os.urandom(10), "big")
    rand_a = (rand >> 62) & 0x0FFF
    rand_b = rand & ((1 << 62) - 1)
    val = ((ms & ((1 << 48) - 1)) << 80) | (0x7 << 76) | (rand_a << 64) | (0b10 << 62) | rand_b
    h = f"{val:032x}"
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"

def decode_uuid_v7_ms(u: str) -> int:
    h = u.replace("-", "")
    return int(h[:12], 16)

def generate_ulid(ts_ms: int = None) -> str:
    ms = int(time.time() * 1000) if ts_ms is None else int(ts_ms)
    rnd = int.from_bytes(os.urandom(10), "big")
    combined = ((ms & ((1 << 48) - 1)) << 80) | rnd
    chars = []
    for _ in range(26):
        chars.append(CROCKFORD[combined & 31])
        combined >>= 5
    return "".join(reversed(chars))

def main(argv=None):
    p = argparse.ArgumentParser(description="Generate sortable UUIDv7 and ULID identifiers")
    p.add_argument("-n", type=int, default=3)
    args = p.parse_args(argv)
    out = [{"uuid_v7": uuid_v7(), "ulid": generate_ulid()} for _ in range(args.n)]
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
