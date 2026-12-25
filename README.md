# agents, w0x7y special

my claude code, codex and gemini (antigravity cli) setup in one repo. all three read the same instructions and the same skills, so one edit changes every tool

on a new machine, install `git`, `just`, `python` 3.11 or newer, `gh`, `node`, `uv`, `claude`, `codex` and `agy`. sign in with `gh auth login` first, because this repo is private and the GitHub MCP server uses it. `just setup` also clones [writing-skills](https://github.com/w0x7y/writing-skills). then, from a normal terminal and not from inside an agent, run:

```sh
gh repo clone w0x7y/w0x7y.agents ~/w0x7y.agents
cd ~/w0x7y.agents
just setup
```

`just setup` links everything, installs the plugins and adds the MCP servers. it asks once for the ElevenLabs API key, and you can press Enter to skip it. when it works, the last line says `everything is set up`

then sign in to each tool, sign in to the MCP servers that ask for it and approve the Ponytail hooks when codex asks

| command | what it does |
| --- | --- |
| `just setup` | links, plugins and MCP servers. safe to run again |
| `just link` | links only. run it after you add or delete a skill, or move this folder |
| `just status` | shows what is missing |

if a real file is in the way of a link, the script moves it to `~/.local/state/agents-backup/` first

**what to edit**

~ [AGENTS.md](AGENTS.md), the shared instructions, linked as `CLAUDE.md`, `AGENTS.md` and `GEMINI.md`\
~ [skills](skills/), one folder per skill, linked into all three tools\
~ [office-skills](office-skills/), PDF, Word, PowerPoint and Excel skills for codex and gemini. claude gets its own from claude.ai\
~ [claude](claude/), settings, MCP servers and the GitHub sign-in helper\
~ [codex](codex/), starting config and approved commands\
~ [gemini](gemini/), MCP servers and the plugin that holds the Gemini copy of Ponytail\
~ [scripts/agents.py](scripts/agents.py), the script behind the `just` commands

> [!WARNING]
> never put an API key in this repo. the MCP files use `${ELEVENLABS_API_KEY}`, and the script writes the real key only into each tool's own config

claude and codex write to `claude/settings.json` and `codex/default.rules` through the links, so check `git diff` before you commit

codex keeps its own `~/.codex/config.toml`, because it stores keys and trusted folders there. `just setup` only adds what is missing, so to change something that is already there, edit that file too. the same goes for MCP servers in all three tools

skills made by other people keep their own licenses
