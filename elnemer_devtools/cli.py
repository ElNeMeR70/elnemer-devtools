#!/usr/bin/env python3
import sys
import importlib
from elnemer_devtools import COMMANDS, __version__

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        print(f"elnemer-dev v{__version__} — Unified Sovereign Developer Toolkit (32 Zero-Dep CLI Tools)")
        print("Usage: elnemer-dev <tool-name> [tool-args...]\n")
        print("Available subcommands:")
        for cmd in sorted(COMMANDS.keys()):
            print(f"  - {cmd}")
        return 0
    if args[0] in ("-V", "--version", "version"):
        print(f"elnemer-dev {__version__}")
        return 0
    if args[0] == "list":
        for cmd in sorted(COMMANDS.keys()):
            print(cmd)
        return 0
    cmd = args[0]
    if cmd not in COMMANDS:
        print(f"Unknown tool '{cmd}'. Run 'elnemer-dev --help' to list all {len(COMMANDS)} tools.", file=sys.stderr)
        return 1
    mod = importlib.import_module(f"elnemer_devtools.modules.{COMMANDS[cmd]}")
    mod.main(args[1:])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
