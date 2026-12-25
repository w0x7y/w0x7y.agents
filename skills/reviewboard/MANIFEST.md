Put `reviewboard.toml` in the review folder to set titles and order, or to let the user pick between options.

```toml
title = "HUD"    # same name every round
summary = "Brighter gauges."

[[sections]]
title = "Main HUD"

[[sections.items]]
title = "Oxygen gauge"
before = "Before/hud.png"
after = "After/hud.png"
note = "Raised the contrast."

[[sections.items]]
title = "Camp"
media = "After/camp.png"

[[sections.items]]
title = "Logo"
options = ["round.png", "sharp.png"]
option_labels = ["Round", "Sharp"]
```

- Each item has `media`, or `before` and `after`, or at least two `options`. Its files are all images, all videos, all sounds or all text.
- Paths start from the review folder and stay inside it.
- Only listed items show up. Add `include_unlisted = true` at the top to show the rest too.
- For a board without groups, use `[[items]]` instead of `[[sections.items]]`.
