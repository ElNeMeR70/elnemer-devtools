import ast, os, json, argparse

def scan_python_source(src: str) -> dict:
    tree = ast.parse(src)
    imported = {}
    defined_private = {}
    used_names = set()
    unreachable = []
    high_complexity = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                imported[n.asname or n.name.split(".")[0]] = node.lineno
        elif isinstance(node, ast.ImportFrom):
            for n in node.names:
                if n.name != "*":
                    imported[n.asname or n.name] = node.lineno
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            used_names.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("_") and not node.name.startswith("__"):
                defined_private[node.name] = node.lineno
            branches = sum(1 for sub in ast.walk(node) if isinstance(sub, (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.BoolOp))) + 1
            if branches >= 10:
                high_complexity.append({"function": node.name, "line": node.lineno, "complexity": branches})
            for i, stmt in enumerate(node.body[:-1]):
                if isinstance(stmt, (ast.Return, ast.Raise)):
                    unreachable.append({"function": node.name, "line": node.body[i + 1].lineno})
                    break

    unused_imports = [{"name": k, "line": ln} for k, ln in imported.items() if k not in used_names]
    unused_funcs = [{"name": k, "line": ln} for k, ln in defined_private.items() if k not in used_names]
    return {"unused_imports": unused_imports, "unused_private_functions": unused_funcs, "unreachable_code": unreachable, "high_complexity": high_complexity}

def main(argv=None):
    p = argparse.ArgumentParser(description="Scan Python file for dead code via AST")
    p.add_argument("target", nargs="?", default="import math, sys\ndef _unused():\n    return 1\n    x = 2\nprint(math.pi)")
    args = p.parse_args(argv)
    src = open(args.target, encoding="utf-8").read() if os.path.exists(args.target) else args.target
    print(json.dumps(scan_python_source(src), indent=2))

if __name__ == "__main__":
    main()
