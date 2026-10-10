# viva-jinyi.github.io

Keeps the old POOPIEMATE addresses working after the repositories moved to the [poopiemate](https://github.com/poopiemate) organization.
App versions up to 2.0.0 and the store listings still open these URLs, and a GitHub Pages address belongs to the account that serves it.

| Old address | Now |
|---|---|
| `viva-jinyi.github.io/poopiemate-legal/privacy-ko` (and `terms-*`, `support-*`, `licenses-*`) | Same page, copied from [poopiemate.com](https://poopiemate.com/privacy/) — text and design match, canonical points to poopiemate.com |
| `viva-jinyi.github.io/poopiemate-website/…` | Forwards to the same path on [poopiemate.com](https://poopiemate.com) |

After changing the policy pages in [`poopiemate/poopiemate-website`](https://github.com/poopiemate/poopiemate-website) (`src/legal/`):

```bash
python3 src/build.py   # copies the freshly built pages into poopiemate-legal/
git add -A && git commit -m "Refresh policy pages" && git push
```
