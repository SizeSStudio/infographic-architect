# Westwell Branding For Infographics

Use this reference when an infographic, SVG, imagegen prompt, or PPT asset is Westwell-facing or the user asks for Westwell style. It summarizes the applied rules from `westwell-brand`; the official source remains `/Users/sizes-studio/.codex/skills/westwell-brand/SKILL.md`.

## Palette

Use exact official values:

| Role | Color |
| --- | --- |
| Primary headings, main rails, key connectors | `#001BA6` |
| Cyan accent, data flow, highlights | `#00B3FF` |
| Green accent, intelligence/platform/optimization | `#00B700` |
| Bright highlight only, not large fills | `#00FF2D` |
| Secondary blue panels | `#0084D4` |
| Teal accent | `#2CCCD3` |
| Light blue accent | `#5BC2E7` |
| Page/section background | `#F4F6FB` |
| Borders/gridlines | `#E4E7F4` |
| Body gray | `#545859` |
| Dark text | `#1A1D2E` |

Avoid approximate blues and large orange, red, yellow, purple, brown, or generic dark-green fills. If warning or risk must be shown, use Key Blue outlines, dashed boundaries, icon emphasis, label language, opacity, or small accent markers instead of large off-brand warning fills.

## SVG Style Rules

- Light content graphics: white or `#F4F6FB` background, title in `#001BA6`, body in `#545859` or `#1A1D2E`.
- Cards: white fill, `#E4E7F4` border, 8-12 px radius.
- Primary module headers: `#001BA6` fill with white text.
- Intelligence/platform modules: use `#00B700`, `#00B3FF`, `#2CCCD3`, or pale panels with Key Blue text.
- Connectors: `#001BA6` for primary path, `#00B3FF` for data, `#00B700` for optimization/feedback.
- Icons: point-and-line motif, rounded stroke, small filled node terminals, normally `#001BA6`.
- Do not embed a logo inside every standalone SVG template unless the deliverable is a finished branded slide. Logo placement belongs to the PPT/page layer.

## PPT Rules

- These page-shell rules apply only when the infographic is explicitly `full-slide`.
- Cover/section slides: dark Key Blue `#001BA6`, white title, cyan/green geometric accents.
- Content slides: white/off-white background, top-left Key Blue title, small "Make a WELL Change" top-right when appropriate, bottom light-gray arc pattern if building full slides.
- Keep the 2.3 cm left margin and 1 cm top margin clear on finished PPT pages.
- Use official logo files from `westwell-brand/assets/` at the slide layer.
- For `embedded-primary` and `supporting` assets, use a transparent component canvas and apply only palette, typography, icon, connector, and local-label rules. Exclude the slide title, logo, tagline, footer, page number, decorative page background, and page-level margins; the presentation shell owns them.

## Imagegen Prompt Add-On

```text
Brand style:
Use Westwell 2026 visual language. Clean white/off-white background, Key Blue #001BA6 headings and primary modules, cyan #00B3FF and green #00B700 accents, bright green #00FF2D only for small highlights, light-gray borders #E4E7F4, body text #545859.
Use point-and-line style icons with small circular node terminals.
Avoid generic PowerPoint colors and avoid large red, orange, yellow, or purple regions.
Do not invent logos. If a logo is needed, reserve a clean top-left area for the official Westwell logo to be placed later.
```

## Chart Series

Use this order: `#001BA6`, `#00B3FF`, `#00B700`, `#0084D4`, `#2CCCD3`, `#5BC2E7`. Grid lines: `#E4E7F4`. Highlighted values: `#001BA6`.
