# Imagegen Infographic Guidance

Use this reference when the user wants a generated architecture image, a high-polish proposal graphic, or a strong visual reference before building editable SVG/PPT output.

## Mode Choice

| User Need | Recommended Output | Why |
| --- | --- | --- |
| "生图", fast visual concept, impressive proposal image | Imagegen PNG/JPG | Best visual richness and composition speed |
| Exact labels, editable PPT diagram, repeatable template | SVG | Deterministic text and layout control |
| Complete client presentation | PPT/PPTX | Slide-level packaging and speaker flow |
| Mermaid/document diagram upgrade | SVG by default, imagegen reference optional | Preserve semantics and improve visual hierarchy |
| Dense technical diagram or ER/sequence/state chart | SVG/HTML/DSL | Accuracy matters more than painterly polish |

If the user asks to choose, present these options directly. If they already selected one, do not ask again.

## Reference Then Redraw

Use this when imagegen looks better than the current hand-drawn diagram, but the final artifact must be editable or text-accurate.

1. Understand the business story and diagram semantics.
2. Generate one high-quality 16:9 reference image with short labels and a strong central metaphor.
3. Inspect the image for layout, rhythm, focal center, and visual density.
4. Redraw the composition as SVG or PPT with controlled text, stable spacing, and project-specific labels.
5. Run visual QA on the rendered output.

Do not copy generated text blindly. Use the generated image as art direction, not as the source of truth.

## Architecture Image Prompt Template

Use this structure with the image generation workflow. Keep labels short; generated text is less reliable than SVG text.

```text
Use case: infographic-diagram
Asset type: 16:9 enterprise solution architecture slide / proposal infographic
Primary request: <one sentence describing the solution and domain>
Audience: executive, presales, public-sector/client decision makers
Visual metaphor: <command center / digital twin map / event bus / world model / multi-agent loop / layered platform / deployment topology>

Scene/backdrop:
Clean white enterprise architecture infographic, not a photo, not a marketing hero.
Use a realistic domain object in the center when relevant: venue floor map, port yard map, road network, asset graph, or operating loop.

Layout contract:
Top: concise Chinese title and short subtitle.
Left rail: data/sensing/input sources.
Center: main scenario model or platform core with the strongest visual detail.
Right rail: decision, command, output, or action modules.
Bottom band: multi-agent collaboration, governance, value outcomes, or implementation phases.
Optional small legend only if it improves comprehension.

Style/medium:
Premium enterprise architecture infographic, crisp vector-like modules, subtle depth, thin borders, clean icons, readable Chinese typography, semantic colors.
Use blue for sensing/data, teal/green for intelligence/platform, orange for command/action, red only for risk/safety.
For Westwell-facing output, use the official Westwell palette instead: Key Blue #001BA6, Transition Blue #00B3FF, Symbiosis Green #00B700, New-Intelligence Green #00FF2D, light blue #5BC2E7, teal #2CCCD3, off-white #F4F6FB, border gray #E4E7F4, body gray #545859. Avoid large orange, red, yellow, or purple regions.

Text policy:
All visible text should be simplified Chinese, short, business-readable labels.
Use exact labels only when provided; otherwise keep labels approximate and minimal.
Avoid paragraphs, tiny captions, and dense technical copy.

Constraints:
No decorative blobs, no stock-photo people, no random logos, no watermark, no extra brand names.
No overlapping text, no clipped labels, no illegible microcopy, no purely abstract flowchart.
The image should be understandable at slide-sorter size.
```

## Strong Prompt Moves

- Name the artifact: "16:9 enterprise solution architecture slide" or "proposal infographic".
- Name the central metaphor explicitly. Imagegen performs better when the visual center is concrete.
- Ask for a domain object in the center, not just boxes and arrows.
- Use rails and bands: left inputs, center model, right outputs, bottom agents/value.
- Keep all text short. If exact text matters, generate a reference image and redraw text in SVG/PPT.
- Use negative constraints against stock imagery, decorative backgrounds, random logos, tiny text, and overlaps.

## Westwell Prompt Add-On

Append this block when the generated image is Westwell-facing:

```text
Brand style:
Use Westwell 2026 visual language. Clean white/off-white background, Key Blue #001BA6 headings and primary modules, cyan #00B3FF and green #00B700 accents, bright green #00FF2D only for small highlights, light-gray borders #E4E7F4, body text #545859.
Use point-and-line style icons with small circular node terminals.
Avoid generic PowerPoint colors and avoid large red, orange, yellow, or purple regions.
Do not invent logos. If a logo is needed, reserve a clean top-left area for the official Westwell logo to be placed later.
```

## Example: Smart Venue Crowd Command

```text
Use case: infographic-diagram
Asset type: 16:9 enterprise solution architecture slide / proposal infographic
Primary request: Smart crowd management architecture for a large exhibition center command system.
Audience: public security command center, presales decision makers
Visual metaphor: venue digital twin map with multi-agent command center

Scene/backdrop:
Clean white enterprise architecture infographic, not a photo.
Center shows a simplified exhibition venue floor map with heatmap zones, CCTV points, gates, crowd density, bottlenecks, and evacuation arrows.

Layout contract:
Top: title "智慧场馆人流管理总体架构" and subtitle "多源感知融合 · 数字孪生建模 · 多智能体研判 · 风险预警联动 · 指挥行动闭环".
Left rail: CCTV 视频, 闸机通行, 巡场采集, 三维拓扑, 展会方案.
Center: 场馆数字孪生, 人流世界模型, AI 中心, 风险热区, 疏散路径.
Right rail: 风险告警, 疏散引导, 警力调度, 信息发布, 记录审计.
Bottom band: 感知智能体, 理解智能体, 预测智能体, 风控智能体, 决策智能体, 执行智能体.

Style/medium:
Premium enterprise architecture infographic, crisp vector-like modules, subtle depth, thin borders, clean icons, readable Chinese typography.
Blue for sensing/data, teal for intelligence/platform, orange for command/action, red only for risks.
Westwell brand variant: Key Blue #001BA6 for title, rails, and main controls; #00B3FF and #00B700 for flows and model accents; #2CCCD3 and #5BC2E7 for secondary modules; neutral panels #F4F6FB and #FFFFFF with #E4E7F4 borders.

Constraints:
No stock-photo people, no random logos, no watermark, no decorative blobs.
No overlapping text, no clipped labels, no illegible microcopy.
```

## When Not To Use Imagegen

- ER diagrams with exact cardinality and field names
- sequence diagrams where every message matters
- state machines with exact transitions
- architecture diagrams that must remain editable by the client
- pages with dense Chinese text or strict label placement
- source-controlled technical diagrams where diffs matter

In these cases, use SVG/HTML/Mermaid/PPT-native construction. Imagegen can still be used as a reference for visual composition.
