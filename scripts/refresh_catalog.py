#!/usr/bin/env python3
"""
Refresh the local Loop Library snapshot.

Downloads the current catalog.json from Forward-Future/loopy's live site,
saves it to data/catalog.json, and regenerates one markdown file per loop
under loops/ plus the CATALOG.md index. Run this whenever you want to pull
in newly published loops instead of relying on a live fetch at use time.

Usage: python3 scripts/refresh_catalog.py [--offline]
  --offline   Regenerate loops/ and CATALOG.md from the existing
              data/catalog.json without re-downloading it.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

CATALOG_URL = "https://signals.forwardfuture.com/loop-library/catalog.json"
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "catalog.json"
LOOPS_DIR = ROOT / "loops"
CATALOG_INDEX = ROOT / "CATALOG.md"


def download_catalog():
    req = urllib.request.Request(CATALOG_URL, headers={"User-Agent": "loop-library-mirror"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_bytes(raw)
    return json.loads(raw)


def load_local_catalog():
    return json.loads(DATA_FILE.read_text())


def slug_link(slug):
    return f"loops/{slug}.md"


def sibling_link(slug):
    return f"{slug}.md"


def render_loop(loop, by_slug):
    lines = [f"# {loop['title']}", ""]
    lines.append(f"- **Slug:** `{loop['slug']}`")
    lines.append(f"- **Number:** {loop['number']}")
    lines.append(f"- **Category:** {loop['category']['label']}")
    lines.append(f"- **Author:** {loop.get('author', 'Unknown')}")
    lines.append(f"- **Published:** {loop.get('published', '?')}")
    lines.append(f"- **Modified:** {loop.get('modified', '?')}")
    lines.append(f"- **Upstream source:** {loop['url']}")
    lines.append("")
    lines.append("## Description")
    lines.append(loop.get("description", "").strip())
    lines.append("")
    lines.append("## Use when")
    lines.append(loop.get("useWhen", "").strip())
    lines.append("")
    lines.append("## Prompt")
    lines.append(f"> {loop.get('prompt', '').strip()}")
    lines.append("")
    if loop.get("steps"):
        lines.append("## Steps")
        for i, step in enumerate(loop["steps"], 1):
            lines.append(f"{i}. {step}")
        lines.append("")
    verification = loop.get("verification") or {}
    if verification:
        lines.append("## Verification")
        if verification.get("title"):
            lines.append(f"**{verification['title']}**")
        if verification.get("detail"):
            lines.append(verification["detail"])
        lines.append("")
    if loop.get("why"):
        lines.append("## Why")
        lines.append(loop["why"])
        lines.append("")
    if loop.get("implementationNote"):
        lines.append("## Implementation note")
        lines.append(loop["implementationNote"])
        lines.append("")
    if loop.get("keywords"):
        lines.append("## Keywords")
        lines.append(", ".join(f"`{k}`" for k in loop["keywords"]))
        lines.append("")
    related = loop.get("related") or []
    if related:
        lines.append("## Related loops")
        for r in related:
            target = by_slug.get(r["slug"])
            link = sibling_link(r["slug"]) if target else r.get("url", "")
            lines.append(f"- [{r['title']}]({link})")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_catalog_index(catalog):
    loops = catalog["loops"]
    by_category = {}
    for loop in loops:
        by_category.setdefault(loop["category"]["label"], []).append(loop)

    lines = [
        "# Loop Library catalog",
        "",
        f"Snapshot of {catalog.get('loopCount', len(loops))} loops from "
        f"[Forward-Future/loopy](https://github.com/Forward-Future/loopy), "
        f"upstream `updated: {catalog.get('updated', '?')}`, "
        f"mirrored locally on {datetime.now(timezone.utc).strftime('%Y-%m-%d')}.",
        "",
    ]
    for category in sorted(by_category):
        lines.append(f"## {category}")
        lines.append("")
        for loop in sorted(by_category[category], key=lambda l: l["number"]):
            lines.append(f"- [{loop['title']}]({slug_link(loop['slug'])}) — {loop['description']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    offline = "--offline" in sys.argv
    if offline:
        if not DATA_FILE.exists():
            print("No data/catalog.json found; run without --offline first.", file=sys.stderr)
            sys.exit(1)
        catalog = load_local_catalog()
    else:
        catalog = download_catalog()

    by_slug = {loop["slug"]: loop for loop in catalog["loops"]}

    LOOPS_DIR.mkdir(parents=True, exist_ok=True)
    existing = {p.name for p in LOOPS_DIR.glob("*.md")}
    written = set()
    for loop in catalog["loops"]:
        out = LOOPS_DIR / f"{loop['slug']}.md"
        out.write_text(render_loop(loop, by_slug))
        written.add(out.name)

    # Remove stale loop files for loops no longer in the catalog.
    for stale in existing - written:
        (LOOPS_DIR / stale).unlink()

    CATALOG_INDEX.write_text(render_catalog_index(catalog))
    print(f"Wrote {len(written)} loop files to {LOOPS_DIR}, refreshed {CATALOG_INDEX.name}.")


if __name__ == "__main__":
    main()
