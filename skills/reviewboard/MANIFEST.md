Reference for `reviewboard.toml` and `reviewboard.json` manifests. Unknown keys fail parsing.

Place the manifest inside `<folder>` for automatic pickup, or pass `-m <path>`. When both exist, `reviewboard.toml` wins. A manifest with only `title` or `summary` still scans the folder. Once it lists items, other files are left out unless `include_unlisted = true`.

```toml
title = "HUD"            # board name; keep it the same for every round
summary = "Updated gauges and remaining open shots."
include_unlisted = false

[[sections]]
title = "Main HUD"
description = "1440p captures with HUD visible."

[[sections.items]]
title = "Oxygen gauge"
before = "Before/hud.png"
after = "After/hud.png"
before_label = "Baseline"
after_label = "Pass 2"
note = "Raised bar contrast and widened the low-air fill."
meta = { resolution = "1440p", fps = "60" }

[[sections.items]]
title = "Camp overview"
media = "After/camp.png"
label = "After"

[[sections.items]]
title = "Logo"
options = ["logos/round.png", "logos/sharp.png"]
option_labels = ["Round", "Sharp"]
```

- Every item sets exactly one of `media`, both `before` and `after`, or `options` with at least two files. All files in one item share a kind: images, videos, sounds or text. Any UTF-8 file up to 2 MB works as text, whatever its extension.
- Items go under `[[sections.items]]`, or under top-level `[[items]]` for a board without groups. A section without items is an error.
- Paths are relative to `<folder>`, even when `-m` points elsewhere, and must stay inside it.
- `title` and `note` default to the file name and to the note files a folder scan would find. Options take no note file, so set `note`. Option labels default to the file names.
- Without `summary`, the board uses root `overview.md` or `notes.md`. Set `summary = ""` for none.
- Every `meta` value is a string. In JSON, leave unused keys out instead of setting them to `null`.
- Answers follow an item's files, so titles and order can change between rounds.
