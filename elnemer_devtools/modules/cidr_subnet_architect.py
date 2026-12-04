import ipaddress, json, argparse

def inspect_cidr(cidr: str, split_prefix: int = None) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = max(0, net.num_addresses - 2) if net.version == 4 and net.prefixlen <= 30 else net.num_addresses
    res = {
        "network": str(net.network_address),
        "netmask": str(net.netmask),
        "broadcast": str(net.broadcast_address),
        "total_ips": net.num_addresses,
        "usable_hosts": hosts,
    }
    if split_prefix and split_prefix > net.prefixlen:
        res["subnets"] = [str(s) for s in net.subnets(new_prefix=split_prefix)]
    return res

def detect_overlaps(cidrs: list) -> list:
    nets = [ipaddress.ip_network(c, strict=False) for c in cidrs]
    overlaps = []
    for i in range(len(nets)):
        for j in range(i + 1, len(nets)):
            if nets[i].overlaps(nets[j]):
                overlaps.append((str(nets[i]), str(nets[j])))
    return overlaps

def main(argv=None):
    p = argparse.ArgumentParser(description="Inspect and split VPC CIDR blocks")
    p.add_argument("cidr", nargs="?", default="10.0.0.0/16")
    p.add_argument("--split", type=int, default=18)
    args = p.parse_args(argv)
    print(json.dumps(inspect_cidr(args.cidr, args.split), indent=2))

if __name__ == "__main__":
    main()
