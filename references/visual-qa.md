# Visual QA

Run this checklist before delivering an infographic.

## Screenshot Review

Render the graphic at the final target size. For PPT 16:9, inspect at 1280x720 or the exported slide. For reusable templates, inspect each template at 100% size before making a contact sheet. Do not rely only on SVG source or thumbnail previews.

Check:

- Does the title fit without touching the edge or another block?
- Is there exactly one primary reading path?
- Can the page be understood at slide-sorter size?
- Are all labels inside their shapes?
- Are connectors crossing important text?
- Are captions still legible?
- Does every colored line or card have semantic meaning?
- Is any area visually overweight compared with its importance?
- Are small-card labels still inside the card after PPT export or PDF conversion?
- Does every section label have breathing room from dividers and panel borders?

## Relationship Readback and Final-Medium Connector Integrity

- Run the **title-cover readback test**: cover the title, subtitle, and speaker explanation, then ask a reviewer to point to the actors, shared object, transferred fact/action, final authority, and callback or gap from the visual alone. Fail if any element can be recovered only from title prose.
- Every connector must have a visible origin and destination. A line that starts or ends ambiguously, disappears behind a panel, or points to a decorative region fails.
- No decorative arrows. Each arrow or line must encode a business action, information transfer, authority action, receipt, exception, or explicitly marked gap.
- Check connector continuity in the **final medium**, not only in source SVG: inspect the exported PowerPoint slide or final HTML screenshot at target size and confirm that every line remains continuous, arrowheads remain attached, endpoints meet their intended nodes, and no crop or z-order change breaks the path.
- Scene imagery is secondary on relationship pages. It may be primary only when spatial reality itself is under review; even then, labels, routes, boundaries, handoff points, evidence status, and decision annotations must remain deterministic overlays.

## Structural Review

- Remove any module that is decorative rather than explanatory.
- Combine tiny peer modules into a grouped band.
- Move secondary detail into a sidecar.
- Replace long sentences inside cards with short labels plus a subtitle or speaker note.
- When the structure is good but labels collide, keep the structure and repair the layout: wrap text, reduce type one step, widen cards, move dividers, or adjust z-order.
- Avoid solving overlap by deleting a meaningful module unless the page also fails the reading-path test.

## Export Stress Review

For PowerPoint work:

1. Render the source SVG at 1280x720.
2. Export to PPTX or PDF when possible.
3. Inspect the exported slide screenshot, not just the SVG preview.
4. Recheck the pages with small cards, section labels near dividers, icon+caption rows, and relationship connectors.
5. Confirm final-medium connector integrity: no broken paths, detached arrowheads, clipped return lines, or endpoints shifted to the wrong actor after export.
6. If text is close to a right edge in SVG, treat it as overflow risk in PPT.

For HTML work, capture the final viewport screenshot at the intended responsive breakpoint and run the same connector-integrity checks after browser layout, scaling, and clipping have applied.

## SVG Lint

When working with local SVG files, run:

```bash
python3 scripts/svg_infographic_lint.py <svg-or-directory>
```

Treat warnings as a prompt for manual visual inspection. The script cannot prove visual quality; it catches common boundary, connector-over-text, and density risks.
