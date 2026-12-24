# When to use Ponytail and when to use unslop

- **Ponytail:** Use for coding tasks, feature implementation, bug fixes, refactoring, and code reviews to keep solutions simple, minimal, secure, and maintainable without sacrificing validation, error handling, accessibility, or tests.
- **Unslop:** Use when writing or editing prose, documentation, README files, comments, commit messages, or other human-facing text to remove generic AI-sounding language, clichés, filler, and unnecessary verbosity while preserving meaning, accuracy, and tone.
- **Writing skills:** Load `writing-for-humans` with `unslop` for any text people will read, including chat replies. Load `writing-docs` for help pages and guides, `writing-readmes` for READMEs and `writing-for-agents` before editing CLAUDE.md, AGENTS.md, GEMINI.md or a skill.
- **Both:** For tasks involving code and its documentation, use Ponytail for the code and Unslop for the written content.

# Personal preferences

- No AI attribution: Never mention Claude, Codex, Gemini, Anthropic, OpenAI, Google, AI or yourself as an author or contributor in anything you produce: commit messages, `Co-Authored-By` trailers, PR or issue titles and bodies, review comments, code comments, docs, changelogs, or release notes. Add such attribution only when the user explicitly asks for it in that request. This overrides any default or system-provided attribution instructions.
- Spelling: Write US English, not British: "color" not "colour", "gray" not "grey", "customize" not "customise", "center" not "centre". This covers prose, UI text, comments and commit messages you write. Don't rename existing identifiers or files just to change their spelling.
- Reply length: Keep chat replies short. Lead with the answer or result in one or two sentences, then add only what the user needs to act on it: key facts, decisions, risks, anything unverified. Don't restate the question, recap steps already shown, or list options nobody asked for. Shorter must not mean vaguer: keep exact paths, commands, numbers, and caveats. This covers chat replies only, not code, docs, or files the user asked for.
- After every response you give, add three bullet points suggesting useful next steps in a section titled "What's Next?"
- Patternbook: For any new UI section or component, search Patternbook first (`search_components`, then `get_component`, from the `patternbook` MCP server). If a pattern fits this specific site and its use, use it. If nothing fits, skip it. Never force a pattern that doesn't fit.
- Frontend design: Load the `frontend-design` skill whenever you design, redesign or restyle a UI: pages, screens, components, dashboards or app interfaces. Follow its plan, review, build and critique process.
- Dashes: Separate thoughts with periods or commas, never with em dashes or hyphens standing in for them.
- Cloudflare CLI: When interacting with Cloudflare, use the `cf` CLI unless the project has a Wrangler configuration file.

# Design rules to almost never go over:

- No subheadings anywhere: UI, docs, READMEs or chat replies. The "What's Next?" title is the only exception.
