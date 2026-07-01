# War Loops: frontend reconstruction

- **Slug:** `war-loops-frontend-designer`
- **Number:** 022
- **Category:** Design
- **Author:** Swayam
- **Published:** 2026-06-18
- **Modified:** 2026-06-19
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/war-loops-frontend-designer/

## Description
A War Loops workflow that captures a real page, builds a static Pencil mirror and moving Forge version, then repairs the weakest fidelity signals.

## Use when
Use War Loops when an authorized interface must be rebuilt from a URL or image and judged on appearance, motion, and responsive behavior.

## Prompt
> Point War Loops at an authorized URL or image. Capture it with a genuine browser and record the layout, styles, content, motion, and responsive behavior. Build a static Pencil mirror and a moving Forge version. Compare both with the source at desktop, tablet, and mobile sizes; repair only the weakest fidelity signals. Stop when every gate passes, progress stalls, or capture is blocked. Finish with the builds, spec, renders, scores, and remaining gaps.

## Steps
1. Capture the source with a genuine browser and extract its design spec, motion, and target viewports.
2. Build the static Pencil mirror and moving Forge version from the verified spec.
3. Judge both across static design, experiential motion, and responsive reflow.
4. Repair the weakest signals without rebuilding what already matches, then repeat to a terminal fidelity decision.

## Verification
**The builds match the source across all three fidelity axes.**
Static appearance, experiential motion, and responsive reflow pass their gates, or the run reports stagnation or a blocked capture.

## Why
War Loops separates a page's still appearance from how it moves and reflows. Its surgical critic targets the weakest measured signals without churning areas that already match.

## Implementation note
The source implementation uses War Loops with Pencil and Forge. Confirm authorization to reproduce the reference, and stop on a bot wall, login gate, or unreliable capture.

## Keywords
`War Loops`, `autonomous frontend designer`, `frontend fidelity`, `visual evaluation loop`, `responsive motion matching`

## Related loops
- [The full product evaluation loop](full-product-evaluation-loop.md)
- [The sub-50 ms page-load loop](sub-50ms-page-load-loop.md)
