Reference for `reviewboard.toml` and `reviewboard.json` manifests. Unknown keys fail parsing.

Place `reviewboard.toml` or `reviewboard.json` inside `<input_dir>` for automatic pickup, or pass `-m <path>`. When both exist, `reviewboard.toml` wins. A manifest with only `title` or `summary` still auto-scans the folder. Once you declare `[[sections]]` or `[[items]]`, unlisted files are skipped unless `include_unlisted = true`. If you omit `summary`, the board falls back to root `overview.md`, `notes.md` or `README.md`, so set `summary` explicitly in follow-up manifests.

```toml
title = "HUD round 2"
summary = "Focused recheck of the updated gauges and remaining open shots."
include_unlisted = false

[[sections]]
id = "hud"
title = "Main HUD"
description = "1440p captures with HUD visible."

[[sections.items]]
id = "oxygen-gauge"
title = "Oxygen gauge"
before = "Before/hud.png"
after = "After/hud.png"
before_label = "Baseline"
after_label = "Pass 2"
note = "Raised bar contrast and widened the low-air fill."
meta = { resolution = "1440p", fps = "60" }

[[sections.items]]
id = "camp-shot"
title = "Camp overview"
media = "After/camp.png"
label = "After"
note = "Standalone shot without a baseline."
```

Manifest rules and quirks:

- Put section items under `[[sections.items]]`. A `[[sections]]` block without `[[sections.items]]` is always dropped and never attaches its title or description to a scanned folder. If every section is empty, the build fails with `No supported media files found` unless `include_unlisted = true`. Use a folder's `notes.md` to describe scanned sections. Top-level `[[items]]` creates its own initial section.
- Every item specifies either both `before` and `after` for a matching image or video pair, or `media` for a single image, video or audio file. `label` is ignored on pairs, and `before_label` and `after_label` are ignored on singles.
- Set `note` on every manifest pair when a note matters. Without `note`, manifest mode checks only beside the `after` file for that exact stem, such as `After/valley.md` or `hud-after.md`, and skips root `valley.md` or `hud.md`. Set `title` too, since the default comes from the `after` filename and turns `hud-after.png` into `Hud after`. Single items get no label unless you set `label`.
- Every media path must be relative to `<input_dir>`, even when `-m` points elsewhere, and must stay inside `<input_dir>` after symlink resolution.
- Every `meta` value must be a string. In `reviewboard.json`, omit unused `meta`, `items`, `sections` or `include_unlisted` keys rather than setting them to `null`.
- While the board title, folder path, item list and media stay the same, browser verdicts follow each item's `id` and survive edits to `note`, labels and `meta`. Set a unique `id` on every item in the first build and keep it, since IDs are lowercased with punctuation converted to hyphens and duplicates receive numeric suffixes by order.
