import json, argparse

def validate_k8s_workload(manifest: dict) -> dict:
    issues = []
    kind = manifest.get("kind", "Unknown")
    spec = manifest.get("spec", {})
    pod_spec = spec.get("template", {}).get("spec", spec)
    if pod_spec.get("hostNetwork"):
        issues.append("HIGH: hostNetwork=true exposes host network namespace.")
    for c in pod_spec.get("containers", []):
        cname = c.get("name", "unnamed")
        img = c.get("image", "")
        if ":" not in img or img.endswith(":latest"):
            issues.append(f"MEDIUM [{cname}]: Image '{img}' should use immutable tag or digest.")
        limits = c.get("resources", {}).get("limits", {})
        if "memory" not in limits or "cpu" not in limits:
            issues.append(f"HIGH [{cname}]: Missing CPU/memory resource limits (OOM/noisy-neighbor risk).")
        if "readinessProbe" not in c or "livenessProbe" not in c:
            issues.append(f"MEDIUM [{cname}]: Missing readinessProbe or livenessProbe.")
        sc = c.get("securityContext", {})
        if sc.get("privileged"):
            issues.append(f"CRITICAL [{cname}]: Container runs in privileged mode.")
    return {"kind": kind, "passed": len(issues) == 0, "issues": issues}

def main(argv=None):
    p = argparse.ArgumentParser(description="Validate Kubernetes workload manifest JSON")
    p.add_argument("manifest", nargs="?", default='{"kind":"Deployment","spec":{"template":{"spec":{"containers":[{"name":"api","image":"app:latest"}]}}}}')
    args = p.parse_args(argv)
    print(json.dumps(validate_k8s_workload(json.loads(args.manifest)), indent=2))

if __name__ == "__main__":
    main()
