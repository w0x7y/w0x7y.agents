# agents, w0x7y special

my claude code, codex and gemini (antigravity cli) setup in one repo. all three read the same instructions and the same skills, so one edit changes every tool

i use [T3 Code](https://github.com/pingdotgg/t3code) to run my agents. you don't need it, everything here also works from a terminal

on a new machine, install `git`, `just`, `python` 3.11 or newer, `gh`, `node`, `uv`, `claude`, `codex` and `agy`. sign in with `gh auth login` first, because the GitHub MCP server uses that login. the `roundtwo` skill needs [roundtwo](https://github.com/w0x7y/roundtwo), and the Blender and Godot MCP servers need those apps

> [!IMPORTANT]
> `just setup` puts my instructions, settings and skills in place of yours. files that are in the way move to `~/.local/state/agents-backup/` first. if you're not me, fork this repo and edit [AGENTS.md](AGENTS.md) and [claude/settings.json](claude/settings.json) before you run it

from a normal terminal and not from inside an agent, run:

```sh
git clone https://github.com/w0x7y/w0x7y.agents ~/w0x7y.agents
cd ~/w0x7y.agents
just setup
```

`just setup` links everything, clones [writing-skills](https://github.com/w0x7y/writing-skills) to `~/GitRepo/writing-skills`, installs the [Ponytail](https://github.com/DietrichGebert/ponytail) plugin in all three tools and adds the MCP servers. it asks once for the ElevenLabs API key, and you can press Enter to skip it. when it works, the last line says `everything is set up`. if you skipped the key, it also reminds you to run `just setup` again when you have one

then sign in to each tool, sign in to the MCP servers that ask for it and approve the Ponytail hooks when codex asks

| command | what it does |
| --- | --- |
| `just setup` | links, plugins and MCP servers. safe to run again |
| `just link` | links only. run it after you add or delete a skill, or move this folder |
| `just status` | shows what is missing |

**what to edit**

~ [AGENTS.md](AGENTS.md), the shared instructions, linked as `CLAUDE.md`, `AGENTS.md` and `GEMINI.md`\
~ [skills](skills/), one folder per skill, linked into all three tools\
~ [office-skills](office-skills/), PDF, Word, PowerPoint and Excel skills for codex and gemini. claude gets its own from claude.ai\
~ [claude](claude/), settings, MCP servers and the GitHub sign-in helper\
~ [codex](codex/), starting config with the MCP servers\
~ [gemini](gemini/), MCP servers and the rule that keeps Ponytail always on\
~ [scripts/agents.py](scripts/agents.py), the script behind the `just` commands

> [!WARNING]
> never put an API key in this repo. the MCP files use `${ELEVENLABS_API_KEY}`, and the script writes the real key only into each tool's own config

claude writes to `claude/settings.json` through the link, so check `git diff` before you commit

codex keeps its own `~/.codex/config.toml`, because it stores keys and trusted folders there. `just setup` only adds what is missing, so to change something that is already there, edit that file too. the same goes for MCP servers in all three tools

my own files use the [MIT license](LICENSE). skills made by other people keep their own licenses. the MIT notices are in [THIRD-PARTY-LICENSES.txt](THIRD-PARTY-LICENSES.txt), and the Apache 2.0 skills have a `LICENSE.txt` in their folders

~ [anthropics/skills](https://github.com/anthropics/skills), `frontend-design` and everything in `office-skills`, Apache 2.0\
~ [mattpocock/skills](https://github.com/mattpocock/skills), `grilling` and `writing-for-agents`, MIT\
~ [emilkowalski/skills](https://github.com/emilkowalski/skills), `animate` and `animate-expo`, MIT\
~ [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack), `unslop`, MIT
