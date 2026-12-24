#!/usr/bin/env python3
"""Stdio wrapper for elevenlabs-mcp: routes non-JSON stdout banner lines to stderr."""
import os, subprocess, sys, threading

uvx = os.path.expanduser("~/.local/bin/uvx")
cmd = [uvx if os.path.exists(uvx) else "uvx", "elevenlabs-mcp"]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=sys.stderr, bufsize=0)

def pump_in():
    try:
        while True:
            chunk = os.read(0, 4096)
            if not chunk:
                break
            proc.stdin.write(chunk)
            proc.stdin.flush()
    finally:
        if proc.stdin:
            proc.stdin.close()

threading.Thread(target=pump_in, daemon=True).start()
for raw in proc.stdout:
    if raw.lstrip().startswith(b"{"):
        sys.stdout.buffer.write(raw)
        sys.stdout.buffer.flush()
    else:
        sys.stderr.buffer.write(raw)
        sys.stderr.buffer.flush()
sys.exit(proc.wait())
