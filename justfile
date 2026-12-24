root := justfile_directory()
agents := root / "scripts" / "agents.py"

# Show available commands
default:
  @just --list

# Set up everything on a new machine: links, plugins and MCP servers
setup:
  @python3 "{{agents}}" setup

# Link instructions, skills and settings for Claude, Codex and Gemini
link:
  @python3 "{{agents}}" link

# Show what is linked and what is missing
status:
  @python3 "{{agents}}" status
