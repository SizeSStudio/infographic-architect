# Imagegen Infographic Guidance

Use this reference only when the composition is genuinely spatial or illustrative, or when the user explicitly requests raster output. Business relationships, information flow, rules, responsibility, decision rights, validation, ROI, evidence, exceptions, callbacks, and operating loops are semantic structures; route them to `visual-grammar.md` and build them deterministically in SVG/PPT.

## Mode Choice

| User need | Recommended output | Why |
| --- | --- | --- |
| Actual yard, venue, road, equipment, or object-rich spatial composition | Verified imagery or imagegen scene plus deterministic SVG/PPT overlay | The scene carries spatial context; the overlay carries exact claims. |
| Explicit raster request | Imagegen is allowed for the raster layer; deterministic structure may be composited and rasterized | Raster delivery does not waive semantic or exact-text control. |
| Exact labels, relationship flows, decision rights, editable PPT diagram | SVG/PPT | Deterministic text, connectors, boundaries, and later editing. |
| Complete client presentation | PPT/PPTX | Slide-level packaging and speaker flow. |
| Mermaid/document diagram upgrade | SVG by default | Preserve semantics and improve hierarchy without generated geometry. |
| Dense ER, sequence, state, C4, or technical diagram | SVG/HTML/DSL | Accuracy matters more than painterly polish. |

If the user asks to choose, present these options directly. If they already selected one, do not ask again. An explicit raster request controls the delivery medium, not the truth model: relationship structure must still be authored deterministically before compositing or rasterizing.

## Spatial Reference, Then Deterministic Overlay

Use this only for actual spatial or illustrative composition.

1. Establish the spatial source of truth: verified site image, map, plan, surveyed geometry, or a clearly labeled illustrative scene.
2. Generate or inspect one high-quality reference image only for scene composition, depth, focal center, and object density.
3. Do not let generated geometry invent distances, turns, handoff locations, access limits, or operational boundaries.
4. Add exact labels, routes, boundaries, handoff points, evidence states, and decision annotations as deterministic SVG/PPT overlays.
5. Inspect the final composed PowerPoint/HTML screenshot, not only the source layers.

Never copy generated text blindly. Exact final text, actors, arrows, connectors, authority boundaries, exceptions, callbacks, and receipt paths must come from the deterministic overlay. Imagegen may own pixels in a scene; it does not own semantic claims.

## Spatial Image Prompt Template

Use this structure with the image generation workflow. Keep generated text absent or minimal; add exact final text in SVG/PPT.

```text
Use case: infographic-diagram
Asset type: 16:9 enterprise spatial or illustrative scene for a proposal page
Primary request: <one sentence describing the real or illustrative domain scene>
Audience: executive, presales, public-sector/client decision makers
Spatial subject: <yard map / venue floor / road network / equipment layout / object-rich operating scene>

Scene/backdrop:
Clean white enterprise visual, not a marketing hero.
Use the verified domain object or clearly state that the scene is illustrative.
Preserve open space for deterministic labels and overlays.

Composition contract:
Center: the spatial subject with the strongest visual detail.
Edges: quiet context only; do not generate business-flow rails or decision logic.
Overlay reserve: clear zones for routes, boundaries, handoff points, evidence markers, and a compact legend to be added later.

Style/medium:
Premium enterprise illustration, crisp geometry, subtle depth, restrained semantic colors.
For Westwell-facing output, use Key Blue #001BA6, Transition Blue #00B3FF, Symbiosis Green #00B700, New-Intelligence Green #00FF2D, light blue #5BC2E7, teal #2CCCD3, off-white #F4F6FB, border gray #E4E7F4, and body gray #545859.

Text policy:
Do not generate final labels or paragraphs.
Any unavoidable generated text must be approximate and will be replaced.

Constraints:
No decorative blobs, stock-photo people, random logos, watermark, invented site facts, or fake map labels.
No generated arrows, authority boundaries, or decision-right markers.
```

## Strong Prompt Moves

- Name the actual spatial subject rather than asking for a generic architecture infographic.
- State whether the scene is evidence-backed or illustrative.
- Reserve quiet regions for deterministic overlays.
- Use negative constraints against invented geography, random text, logos, decorative backgrounds, and generated arrows.
- Keep all exact final labels and claims out of the generated layer.

## Relationship and Presales Routing Rule

Send relationship, decision, validation, ROI, responsibility, evidence-chain, task-journey, discontinuity, object-architecture, and operating-loop patterns to `visual-grammar.md`. Complete the semantic contract there and build the main structure as deterministic SVG/PPT. Imagegen cannot substitute for or art-direct that structure merely because it looks plain. If a real spatial scene materially helps, it may remain a secondary layer; only when spatial reality itself is the decision object may the scene become primary.

## Westwell Prompt Add-On

Append this block when the generated spatial or illustrative layer is Westwell-facing:

```text
Brand style:
Use Westwell 2026 visual language. Clean white/off-white background, Key Blue #001BA6 headings and primary modules, cyan #00B3FF and green #00B700 accents, bright green #00FF2D only for small highlights, light-gray borders #E4E7F4, body text #545859.
Use point-and-line style icons with small circular node terminals.
Avoid generic PowerPoint colors and avoid large red, orange, yellow, or purple regions.
Do not invent logos. If a logo is needed, reserve a clean top-left area for the official Westwell logo to be placed later.
```

## Example: Smart Venue Spatial Base

```text
Use case: infographic-diagram
Asset type: 16:9 enterprise spatial base for a smart crowd-management proposal
Primary request: Evidence-backed exhibition-center floor context for crowd-density and evacuation review.
Audience: public security command center, presales decision makers
Spatial subject: verified venue floor plan with entrances, halls, corridors, and public zones

Scene/backdrop:
Clean white enterprise visual, not a photo and not a marketing hero.
Preserve the verified floor-plan geometry. Show restrained zone depth and subtle crowd-density texture only where supported.

Composition contract:
Keep the venue floor plan central and leave clear overlay space around entrances, bottlenecks, and evacuation corridors.
Do not generate route arrows, risk labels, command modules, or final Chinese text.

Style/medium:
Premium enterprise spatial illustration with crisp vector-like geometry and subtle depth.
Westwell palette: #001BA6 for primary anchors; #00B3FF, #00B700, #2CCCD3, and #5BC2E7 for restrained accents; #F4F6FB and #FFFFFF panels with #E4E7F4 borders.

Constraints:
No stock-photo people, random logos, watermark, decorative blobs, invented rooms, invented exits, fake measurements, or generated labels.
```

After generation, add all exact zone names, routes, boundaries, handoff points, risks, decisions, and callbacks as deterministic SVG/PPT overlays.

## When Not To Use Imagegen

- business or information-flow diagrams where every transfer matters
- responsibility swimlanes and decision-right maps
- evidence chains, validation scorecards, and ROI guardrails
- ER diagrams with exact cardinality and field names
- sequence diagrams where every message matters
- state machines with exact transitions
- editable client architecture diagrams
- pages with dense Chinese text or strict label placement
- source-controlled technical diagrams where diffs matter

Use SVG/HTML/Mermaid/PPT-native construction in these cases. A secondary generated layer is allowed only for actual spatial or illustrative context and must not define the semantic structure.
