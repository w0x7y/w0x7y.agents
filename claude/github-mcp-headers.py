#!/usr/bin/env python3
"""Supply GitHub MCP headers using the existing GitHub CLI login."""
import json
import subprocess
import sys

result = subprocess.run(
    ["/usr/bin/gh", "auth", "token", "--hostname", "github.com"],
    capture_output=True, text=True, timeout=8,
)
if result.returncode or not result.stdout.strip():
    print("GitHub CLI authentication is unavailable. Run gh auth login.", file=sys.stderr)
    raise SystemExit(1)
print(json.dumps({"Authorization": "Bearer " + result.stdout.strip()}))
