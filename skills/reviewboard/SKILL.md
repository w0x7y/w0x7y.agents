---
name: reviewboard
description: Build a local HTML review board from screenshots, renders, videos or audio with the reviewboard CLI. Use when the user wants to compare before-and-after media or approve a set of visual or audio assets, or shares "# Review feedback:" Markdown from a board.
---

To build a board, follow steps 1 to 3. When the user shares `# Review feedback:` Markdown from a board, start at step 4. Run `reviewboard --help` for CLI flags.

1. Stage media in a persistent folder that outlives the session. Copy files into the folder rather than symlinking outside it, keep one file per stem on each side and convert unsupported formats before staging.

```text
captures/
  overview.md          # root summary: overview.md, then notes.md, then README.md
  Before/valley.png    # paired with After/valley.png
  After/valley.png
  valley.md            # pair note sits beside Before/ and After/, or inside After/
  hud-before.png       # inline pair: before or after as a prefix or suffix, joined by -, _ or .
  hud-after.png
  hud.md               # inline pair note uses the shared stem
  Motion/
    notes.md           # section description: notes.md, then README.md
    Before/climb.mp4   # pairing folders work at root or one section deep
    After/climb.mp4
```

The CLI checks only the extension, not whether a browser can play the file. Prefer H.264 MP4 or WebM over `.mov`. Supported extensions:

- Images: `png`, `jpg`, `jpeg`, `webp`, `gif`, `avif`, `svg`
- Videos: `mp4`, `webm`, `mov`, `m4v`
- Audio: `ogg`, `mp3`, `wav`, `flac`, `m4a`, `opus`

Pairing applies to matching image or video families only. Audio stays standalone. Pointing `reviewboard` at a project root pulls its `README.md` into the board summary, so stage captures in their own subfolder. When you need explicit item order, custom labels, per-item metadata or mismatched pair filenames, read [MANIFEST.md](MANIFEST.md) before writing `reviewboard.toml`. Step 1 is done when every intended asset is copied in a browser-playable format with matching pair stems and notes in place.

2. Count expected pairs and singles separately before running the CLI. Run `reviewboard <input_dir> -o <final_output.html>` with `-o` at the final destination, since media links are written relative to the output file. If `reviewboard` is missing from `PATH`, install it with `cargo install --path /home/idan/GitRepo/experiments/reviewboard`. Pass `--open` only when the user asks to launch a browser.

3. Verify exit code 0, then compare your expected pair and single counts against `grep -o '"kind":"[a-z-]*"' <final_output.html> | sort | uniq -c`, where `image-pair` and `video-pair` are pairs. Search the HTML for a short plain phrase from each note, without quotes, `<`, `>`, `&` or line breaks, to confirm every note attached. Hand the user the absolute path to the HTML file and note that moving or sending the HTML without its media folder breaks the links.

4. Resolve every cited path in the shared `# Review feedback:` Markdown against its `Paths are relative to` line. That folder is `<input_dir>` in step 5. Act on every `Changes requested` entry and every `Comment:` or `At <time>:` note regardless of status, and report items under `Not reviewed yet` as still open. If a `Changes requested` entry has no comment or time note, ask the user what to change before editing. Step 4 is done when every `Changes requested` entry, `Comment:` and `At <time>:` note has a fix, an answer or a stated reason.

5. For each visual or audio fix, update the source, recapture and overwrite only the `After` file or the standalone `File`, keeping `Before` untouched unless the user asked for a new baseline. If every item is approved and nothing changed, report that and stop. Regenerating after changing the board title, folder path, item list or any media file starts with no saved verdicts, while an older HTML file keeps its old verdicts yet loads the new media. For a follow-up round, write a focused manifest using [MANIFEST.md](MANIFEST.md) that sets `title` and `summary` and lists every item except those approved and left unchanged. Put the round number in `title`, such as `HUD round 2`, so the board starts without old verdicts, and set each item's `note` to what changed or why it did not. Run `reviewboard <input_dir> -m <input_dir>/round-<n>.toml -o <input_dir>/round-<n>.html` and note previously approved items in your handoff. Regenerate the full board instead only when the user wants every item reviewed again. In either case, repeat step 3 on the new board and tell the user to close the old board, or reload it if you overwrote the same file.
