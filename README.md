# Loop Library (local mirror)

A local, self-contained snapshot of the [Loop Library](https://signals.forwardfuture.com/loop-library/)
published by [Forward-Future/loopy](https://github.com/Forward-Future/loopy),
plus the `loopy` agent skill adapted to read from this snapshot instead of
fetching the live site on every use.

## Why this exists

The upstream `loopy` skill treats `signals.forwardfuture.com` as the source of
truth and fetches it live. This repo instead keeps a versioned, offline copy
of the catalog (`data/catalog.json`) and generates readable per-loop files
from it, so you can browse, grep, fork, and diff the loop library like any
other repo — and refresh it deliberately instead of on every invocation.

## Layout

- `data/catalog.json` — raw upstream catalog snapshot.
- `loops/*.md` — one readable file per loop, rendered from the snapshot
  (prompt, steps, verification, why, related loops).
- `CATALOG.md` — index of all loops grouped by category.
- `skills/loopy/` — the installable Claude Code / Codex / Cursor skill,
  adapted to search the local snapshot first (see `SKILL.md`).
- `scripts/refresh_catalog.py` — re-downloads `catalog.json` and regenerates
  `loops/` and `CATALOG.md`.

## Refreshing the snapshot

```
python3 scripts/refresh_catalog.py
```

Add `--offline` to only regenerate `loops/` and `CATALOG.md` from the
`data/catalog.json` already on disk (no network access).

## Attribution

Loop content, the `loopy` skill, and its design were created by
[Forward Future](https://github.com/Forward-Future) and are mirrored here
under the upstream MIT license (see `LICENSE`). This is an unofficial,
personal mirror — not affiliated with Forward Future. Check
https://github.com/Forward-Future/loopy for the canonical, up-to-date source.

Snapshot captured: 2026-07-01 (upstream catalog `updated: 2026-06-26`,
70 loops).
