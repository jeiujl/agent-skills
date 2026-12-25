#!/usr/bin/env python3
"""
Validate that the Claude Banana MCP server is properly configured.

Checks:
1. Claude Code ~/.claude.json has the MCP entry
2. API key is present
3. Node.js/npx is available
4. Output directory exists or can be created

Usage:
    python3 validate_setup.py
"""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

# With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
SETTINGS_PATH = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home()) / ".claude.json"
MCP_NAME = "nanobanana-mcp"
MCP_PACKAGE = "@ycse/nanobanana-mcp"
OUTPUT_DIR = Path.home() / "Documents" / "nanobanana_generated"


def check(label: str, passed: bool, detail: str = "") -> bool:
    status = "PASS" if passed else "FAIL"
    msg = f"  [{status}] {label}"
    if detail:
        msg += f": {detail}"
    print(msg)
    return passed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the Claude Banana MCP server setup."
    )
    return parser.parse_args()


def main() -> int:
    parse_args()

    print("Claude Banana - Setup Validation")
    print("=" * 40)
    results = []

    # 1. Settings file exists
    results.append(check(
        "Claude Code ~/.claude.json exists",
        SETTINGS_PATH.exists(),
        str(SETTINGS_PATH),
    ))

    if not SETTINGS_PATH.exists():
        print("\nCannot continue without ~/.claude.json.")
        return 1

    # 2. Load and parse settings
    try:
        with open(SETTINGS_PATH, encoding="utf-8-sig") as f:
            settings = json.load(f)
        results.append(check("~/.claude.json is valid JSON", True))
    except ValueError as e:
        results.append(check("~/.claude.json is valid JSON", False, str(e)))
        return 1

    # 3. MCP entry exists
    servers = settings.get("mcpServers", {})
    has_mcp = MCP_NAME in servers
    results.append(check(f"MCP server '{MCP_NAME}' configured", has_mcp))

    if has_mcp:
        mcp = servers[MCP_NAME]

        # 4. Command is npx (on Windows wrapped as: cmd /c npx)
        args = mcp.get("args", [])
        command = mcp.get("command", "(missing)")
        results.append(check(
            "Command is 'npx'",
            command == "npx" or (command == "cmd" and args[:2] == ["/c", "npx"]),
            command,
        ))

        # 5. Package is correct, with or without a version
        has_pkg = any(a == MCP_PACKAGE or str(a).startswith(MCP_PACKAGE + "@") for a in args)
        results.append(check(
            "Package is @ycse/nanobanana-mcp",
            has_pkg,
            str(args),
        ))

        # 6. API key present
        env = mcp.get("env", {})
        key = env.get("GOOGLE_AI_API_KEY", "")
        results.append(check(
            "GOOGLE_AI_API_KEY is set",
            bool(key),
            f"...{key[-4:]}" if len(key) > 12 else "(empty or short)",
        ))

        # 7. Model (optional, so not a check)
        model = env.get("NANOBANANA_MODEL", "")
        print(f"  [INFO] NANOBANANA_MODEL: {model or 'not set, the package default is used'}")

    # 8. Node.js/npx available
    has_npx = shutil.which("npx") is not None
    results.append(check(
        "npx is available in PATH",
        has_npx,
        shutil.which("npx") or "not found",
    ))

    # 9. Output directory
    if OUTPUT_DIR.exists():
        results.append(check("Output directory exists", True, str(OUTPUT_DIR)))
    else:
        try:
            OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            results.append(check("Output directory created", True, str(OUTPUT_DIR)))
        except OSError as e:
            results.append(check("Output directory writable", False, str(e)))

    # Summary
    passed = sum(1 for r in results if r)
    total = len(results)
    print(f"\n{'=' * 40}")
    print(f"Results: {passed}/{total} checks passed")

    if passed == total:
        print("Status: The setup is complete. The API key itself was not tested.")
        return 0
    else:
        print("Status: Some checks failed. Fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
