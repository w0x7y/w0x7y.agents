#!/usr/bin/env python3
"""Link and set up the shared Claude Code, Codex and Gemini (Antigravity) config."""
import getpass
import json
import os
import shutil
import subprocess
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
CLAUDE, CODEX, GEMINI = HOME / ".claude", HOME / ".codex", HOME / ".gemini"
WRITING = HOME / "GitRepo" / "writing-skills"
WRITING_URL = "https://github.com/w0x7y/writing-skills.git"
SKILL_DIRS = [CLAUDE / "skills", HOME / ".agents" / "skills", GEMINI / "config" / "skills"]
BACKUP = HOME / ".local" / "state" / "agents-backup" / time.strftime("%Y%m%d-%H%M%S")


def links():
    """Every managed link, as {link path: path it points to}."""
    out = {
        CLAUDE / "CLAUDE.md": ROOT / "AGENTS.md",
        CODEX / "AGENTS.md": ROOT / "AGENTS.md",
        GEMINI / "GEMINI.md": ROOT / "AGENTS.md",
        CLAUDE / "settings.json": ROOT / "claude" / "settings.json",
        CLAUDE / "helpers" / "github-mcp-headers.py": ROOT / "claude" / "github-mcp-headers.py",
        CODEX / "rules" / "default.rules": ROOT / "codex" / "default.rules",
        GEMINI / "config" / "elevenlabs_mcp_wrapper.py": ROOT / "gemini" / "elevenlabs_mcp_wrapper.py",
        GEMINI / "config" / "plugins" / "migrated-settings": ROOT / "gemini" / "migrated-settings",
    }
    skills = [p.parent for base in (ROOT / "skills", WRITING) for p in sorted(base.glob("*/SKILL.md"))]
    for folder in SKILL_DIRS:
        out.update({folder / s.name: s for s in skills})
    # Claude gets its own copies of these from claude.ai.
    for skill in sorted((ROOT / "office-skills").iterdir()):
        for folder in SKILL_DIRS[1:]:
            out[folder / skill.name] = skill
    # Codex installs review-agent itself, so only the other two need a link to it.
    for folder in (CLAUDE / "skills", GEMINI / "config" / "skills"):
        out[folder / "review-agent"] = CODEX / "skills" / ".system" / "review-agent"
    return out


def link():
    if not WRITING.exists():
        subprocess.run(["git", "clone", "-q", WRITING_URL, str(WRITING)], check=True)
    for folder in SKILL_DIRS:  # drop links to skills that were deleted from the repo
        for old in folder.glob("*"):
            if old.is_symlink() and not old.exists() and old.readlink().is_relative_to(ROOT):
                old.unlink()
                print(f"removed dead link {old}")
    for dst, src in links().items():
        if dst.is_symlink():
            if dst.readlink() == src:
                continue
            dst.unlink()
        elif dst.exists():
            saved = BACKUP / dst.relative_to(HOME)
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(dst, saved)
            print(f"moved your old {dst} to {saved}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.symlink_to(src)
        print(f"linked {dst}")


def load(path):
    return json.loads(path.read_text()) if path.exists() and path.stat().st_size else {}


def missing_servers():
    """MCP servers in this repo that each tool does not have yet."""
    codex_file = CODEX / "config.toml"
    codex_have = tomllib.loads(codex_file.read_text()) if codex_file.exists() else {}
    have = {
        "claude": load(HOME / ".claude.json").get("mcpServers", {}),
        "codex": codex_have.get("mcp_servers", {}),
        "gemini": load(GEMINI / "config" / "mcp_config.json").get("mcpServers", {}),
    }
    want = {
        "claude": load(ROOT / "claude" / "mcp.json"),
        "codex": tomllib.loads((ROOT / "codex" / "config.toml").read_text())["mcp_servers"],
        "gemini": load(ROOT / "gemini" / "mcp.json"),
    }
    return {tool: {n: s for n, s in want[tool].items() if n not in have[tool]} for tool in want}


def status():
    bad = 0
    for dst, src in links().items():
        if not (dst.is_symlink() and dst.readlink() == src):
            bad += 1
            print(f"not linked: {dst}")
        elif not dst.exists():
            print(f"waiting for Codex: {dst} works after you start codex once")
    if not WRITING.exists():
        bad += 1
        print(f"missing: {WRITING}")
    for tool, servers in missing_servers().items():
        # Setup lets you skip the API key, so this is not a failure.
        if servers.pop("elevenlabs", None):
            print(f"{tool} has no elevenlabs server yet: run `just setup` when you have an API key")
        if servers:
            bad += 1
            print(f"{tool} is missing MCP servers: {', '.join(servers)}")
    print("everything is set up" if not bad else "run `just link` for links, or `just setup` for everything")
    return bad


def write_private(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        f.write(text)
    tmp.replace(path)


def add_servers():
    missing = missing_servers()
    values = {"${HOME}": str(HOME)}
    if any("elevenlabs" in servers for servers in missing.values()):
        key = os.environ.get("ELEVENLABS_API_KEY") or getpass.getpass("ElevenLabs API key (Enter to skip): ")
        if key:
            values["${ELEVENLABS_API_KEY}"] = key
        else:
            for servers in missing.values():
                servers.pop("elevenlabs", None)

    def fill(text):
        for name, value in values.items():
            text = text.replace(name, json.dumps(value)[1:-1])
        return text

    # Claude refuses this inside one of its own sessions, so run setup from a normal terminal.
    # The JSON goes through stdin so the key never shows up in the process list.
    for name, server in missing["claude"].items():
        subprocess.run(["claude", "mcp", "add-json", "-s", "user", name, "-"],
                       input=fill(json.dumps(server)), text=True)

    if missing["gemini"]:
        path = GEMINI / "config" / "mcp_config.json"
        config = load(path)
        config.setdefault("mcpServers", {}).update(json.loads(fill(json.dumps(missing["gemini"]))))
        write_private(path, json.dumps(config, indent=2) + "\n")

    path = CODEX / "config.toml"
    old = path.read_text() if path.exists() else ""
    general, *tables = (ROOT / "codex" / "config.toml").read_text().split("\n[")
    have = tomllib.loads(old)
    top = [line for line in general.splitlines() if line and line.split(" = ")[0] not in have]
    new = [f"[{t.strip()}\n" for t in tables if t.split("]")[0].removeprefix("mcp_servers.") in missing["codex"]]
    if top or new:
        # Top-level keys must come before the first table.
        text = "\n".join(top + [old] + [fill(t) for t in new]).strip() + "\n"
        tomllib.loads(text)
        write_private(path, text)


def add_plugins():
    commands = [
        ["claude", "plugin", "marketplace", "add", "DietrichGebert/ponytail"],
        ["claude", "plugin", "marketplace", "add", "anthropics/claude-plugins-official"],
        ["claude", "plugin", "install", "ponytail@ponytail"],
        ["claude", "plugin", "install", "lua-lsp@claude-plugins-official"],
        ["claude", "plugin", "install", "pyright-lsp@claude-plugins-official"],
        ["codex", "plugin", "marketplace", "add", "DietrichGebert/ponytail"],
        ["codex", "plugin", "add", "ponytail@ponytail"],
        # Codex hides what each skill is for by default, which makes it pick skills by name alone.
        ["codex", "features", "disable", "omit_skill_descriptions"],
    ]
    failed = [c for c in commands if subprocess.run(c, stdin=subprocess.DEVNULL).returncode]
    for command in failed:
        print(f"failed: {' '.join(command)}", file=sys.stderr)
    return len(failed)


def setup():
    absent = [tool for tool in ("claude", "codex", "agy") if not shutil.which(tool)]
    if absent:
        sys.exit(f"install these first, then run this again: {', '.join(absent)}")
    link()
    add_servers()
    return add_plugins() + status()


if __name__ == "__main__":
    actions = {"link": link, "status": status, "setup": setup}
    if len(sys.argv) != 2 or sys.argv[1] not in actions:
        sys.exit(f"usage: agents.py {'|'.join(actions)}")
    sys.exit(1 if actions[sys.argv[1]]() else 0)
