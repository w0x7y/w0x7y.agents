---
name: reviewboard
description: Put images, videos, sounds or text files on the user's local review dashboard. Use when the user wants to compare before-and-after versions, pick between options or approve something, or shares "# Review feedback:" Markdown.
---

All boards live on one local dashboard, grouped by project. The user answers there and pastes the feedback to you.

1. Put the files in one folder inside the project. Files with the same name in `Before/` and `After/` become a pair. A `.md` file named like an image, video or sound is its note. For pick-one options, custom titles or order, read [MANIFEST.md](MANIFEST.md).
2. Run `reviewboard <folder> --title "<name>"`. Fix or report every warning, then give the user the printed address. If the dashboard isn't running, tell them to run `reviewboard serve --open`.
3. When feedback arrives, act on every requested change, pick and comment. Ask if a requested change doesn't say what to change. List the items not reviewed yet.
4. Replace the fixed files in `After/`, keep `Before/`, and run the same command with the same title. That adds a new round, and unchanged items keep their answers.

Run `reviewboard --help` for everything else. Leave `~/reviewboard` alone, since the tool manages it.
