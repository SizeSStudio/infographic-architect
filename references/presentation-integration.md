# Presentation Integration

Use this reference when an infographic will appear inside PPT, HTML, PDF, or another composed page. Decide who owns the complete page before drawing.

Sections: Role Decision → Full-Slide Independence Test → Sales Handoff Preservation → Ownership Contract → Architecture-Page Default → Asset Handoff → QA.

## 1. Role Decision

| Role | Use when | Page owner | Infographic output |
|---|---|---|---|
| `full-slide` | One visual model can independently communicate the conclusion, evidence, relationships, and reading path | Infographic | Finished 16:9 page SVG/raster |
| `embedded-primary` | The page needs a separate headline, takeaway, evidence, business explanation, side annotation, or navigation | Presentation | Transparent primary component SVG/raster |
| `supporting` | A small visual only clarifies one fact, comparison, process, or metric | Presentation | Compact transparent component |
| `no-infographic` | Text, number, table, whitespace, photo, or another medium is clearer | Presentation | No asset; return the recommended page treatment |

## 2. Full-Slide Independence Test

Choose `full-slide` only when every answer is yes:

1. Is there one dominant visual thesis rather than several unrelated content blocks?
2. Can the conclusion be understood from the graphic without a separate takeaway panel?
3. Can the necessary evidence live inside the same reading path without becoming microcopy?
4. Can all important labels remain legible at slide-sorter and full-screen scale?
5. Does the graphic avoid needing a separate business-context sidebar or explanatory prose?
6. Will the page still have clear hierarchy after brand, title, and navigation requirements are applied?
7. Can a customer state the reasonable business conclusion and remaining uncertainty without a long seller explanation?
8. Does the graphic show evidence posture or boundary clearly enough to avoid turning a seller-designed architecture into apparent customer proof?

If any answer is no, use `embedded-primary` or `supporting`. Complex architecture is not an exemption; it usually benefits from a presentation shell that frames why the architecture matters.

## 3. Sales Handoff Preservation

When the upstream page brief contains Sales Handoff fields, treat them as a content contract:

- `sales_job` defines the page's decision job; do not replace it with a product tour.
- `primary_stakeholder` guides emphasis and terminology; do not invent a named buyer, stance, or influence level.
- `belief_shift` defines the intended customer reasoning movement; do not turn it into “accept the seller solution.”
- `evidence_posture` determines what can look factual versus hypothetical.
- `reasonable_customer_inference` is the conclusion the visual may support.
- `next_question` keeps the page open for customer judgment and validation rather than a forced CTA.

If no Sales Handoff exists, keep visual decisions generic and ask the presentation owner to supply the commercial framing when it materially affects the page. Do not fabricate urgency, ROI, decision stage, buyer roles, or customer commitments.

## 4. Ownership Contract

### Presentation shell normally owns

- slide title and headline conclusion
- supporting evidence, source, confidence, and boundary
- business context and implications
- page navigation, chapter marker, page number, logo, and tagline
- layout rhythm between the visual and other content

### Infographic asset normally owns

- domain objects and their relationships
- flow, hierarchy, causality, feedback, comparison, or evolution
- internal labels and only the legend required to decode those relationships
- visual focus, connectors, grouping, and local annotations

Do not duplicate the same title, takeaway, evidence, logo, or legend in both layers.

## 5. Architecture-Page Default

For architecture, operating models, and layered platforms:

- Start from the full page composition: headline, why-it-matters takeaway, architecture target box, and any evidence/context area.
- Use `embedded-primary` when the architecture explains the mechanism but the page also needs to explain business meaning, design choices, boundaries, or proof.
- Use `full-slide` only for a genuine overview map whose title, evidence, and annotations can live naturally inside one coherent visual hierarchy.
- Use progressive detail across several pages when one architecture would require unreadable labels. Do not solve density by shrinking type.
- Do not use technical density or branded layer names as credibility substitutes. Keep seller-designed mechanisms visually distinct from Known customer facts, Assumed value, and Missing inputs.

## 6. Asset Handoff

For every generated page-bound asset, record:

```yaml
visual_role: embedded-primary
target_page: 11
target_box: x=420,y=150,w=780,h=480
aspect_ratio: 13:8
background: transparent
owns: objects, relationships, internal labels, local legend
excludes: slide title, takeaway, evidence panel, logo, footer, page number
source_claim: "The operating model connects facts, prediction, decision, and execution"
sales_job: show-change
belief_shift: "from: isolated functions -> to: one testable operating loop"
evidence_ids: [E3, E7]
reasonable_customer_inference: "a closed-loop validation can be tested before full rollout"
open_boundary: "integration scope and ROI inputs remain unconfirmed"
```

For `full-slide`, use `target_box: full-canvas`, set the final canvas, and list every page-level element the asset owns.

## 7. QA

- Review the component at its final placed size, not only at authoring size.
- For embedded assets, inspect a composed-page screenshot before delivery.
- Confirm no title, evidence, brand furniture, or legend is duplicated across layers.
- Confirm the visual still has one primary reading path after placement.
- Confirm the composed page helps the customer form the intended inference without presenter-only explanation.
- Confirm Known, Inferred, Assumed, and Missing claims do not receive the same visual certainty.
- Confirm the page opens the intended next question without presenting a forced procurement CTA.
- If the presentation shell and asset compete for attention, reduce the asset or change the page composition; do not merely recolor it.
