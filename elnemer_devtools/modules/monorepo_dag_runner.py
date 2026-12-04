import json, argparse
from collections import defaultdict, deque

def plan_execution_waves(dep_graph: dict) -> dict:
    nodes = set(dep_graph.keys()) | {d for deps in dep_graph.values() for d in deps}
    in_deg = {n: 0 for n in nodes}
    dependents = defaultdict(list)
    for pkg, deps in dep_graph.items():
        for d in deps:
            dependents[d].append(pkg)
            in_deg[pkg] += 1
    q = deque(sorted(n for n, deg in in_deg.items() if deg == 0))
    waves = []
    visited = 0
    while q:
        wave = list(q)
        q.clear()
        waves.append(wave)
        visited += len(wave)
        next_ready = []
        for u in wave:
            for v in dependents[u]:
                in_deg[v] -= 1
                if in_deg[v] == 0:
                    next_ready.append(v)
        for nr in sorted(next_ready):
            q.append(nr)
    if visited != len(nodes):
        cycle_nodes = sorted(n for n, deg in in_deg.items() if deg > 0)
        raise ValueError(f"Circular dependency detected among: {cycle_nodes}")
    return {"total_packages": len(nodes), "parallel_waves": waves}

def main(argv=None):
    p = argparse.ArgumentParser(description="Compute parallel build waves for monorepo DAG")
    p.add_argument("graph", nargs="?", default='{"web":["ui","sdk"],"api":["sdk","db"],"ui":["tokens"],"sdk":[],"db":[],"tokens":[]}')
    args = p.parse_args(argv)
    print(json.dumps(plan_execution_waves(json.loads(args.graph)), indent=2))

if __name__ == "__main__":
    main()
