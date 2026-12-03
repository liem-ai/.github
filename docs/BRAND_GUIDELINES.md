# LIEM AI Brand Guidelines

The public brand reference for LIEM AI. It covers identity, color,
typography, logo use, visual principles, and tone of voice. It is public-safe
by design and contains no strategy.

## 1. Identity

| Element | Value |
|---|---|
| Name | LIEM AI |
| Full name | Large Intelligence Engineering Model |
| Tagline | Intelligence. Engineered. |
| Positioning | The intelligence layer for the physical world. |

Writing the name:

- Always **LIEM AI**, in capitals, with a space. Not "Liem", "LiemAI", or
  "LIEM.ai".
- "LIEM" alone may refer to the model family or system once "LIEM AI" has
  been introduced in the same text.
- The tagline is two sentences with full stops: **Intelligence. Engineered.**
  Do not join, reorder, or extend it.
- This document makes no statement about trademark registration. Do not use
  the ® or ™ symbols unless and until the founder confirms the status.

## 2. Color palette

| Role | Hex | Use |
|---|---|---|
| Primary background | `#080F1E` | Main dark surface |
| Secondary background | `#142B42` | Panels, cards, and layered surfaces on the primary background |
| Accent | `#36D6CF` | Emphasis, key lines, interactive highlights, the logo's color family |
| Primary text | `#F1F5F9` | Text on either dark background |

The brand is dark-first: the palette is designed around the two dark
backgrounds.

### Contrast

Contrast ratios calculated with the WCAG 2 formula:

| Foreground | Background | Ratio | Suitable for |
|---|---|---|---|
| `#F1F5F9` | `#080F1E` | 17.5 : 1 | All text |
| `#F1F5F9` | `#142B42` | 13.2 : 1 | All text |
| `#36D6CF` | `#080F1E` | 10.6 : 1 | All text and graphics |
| `#36D6CF` | `#142B42` | 8.0 : 1 | All text and graphics |
| `#080F1E` | `#36D6CF` | 10.6 : 1 | Dark text on an accent fill |
| `#080F1E` | `#FFFFFF` | 19.1 : 1 | Text on light surfaces |
| `#36D6CF` | `#FFFFFF` | 1.8 : 1 | **Not for text.** Large graphic shapes only |

Rules:

- Never set text in the accent color on a white or light background.
- On light surfaces, use `#080F1E` for text and the accent only as a
  graphic element.
- Use the accent sparingly. It marks what matters; it is not a fill color
  for large areas.
- Do not introduce additional brand colors without a recorded decision.
  Status colors for interfaces (success, warning, error) are not yet defined.

### Logo color

The supplied logo file is rendered in a teal of approximately `#01EAD7`,
which is brighter than the accent `#36D6CF`. Both are in use as supplied.
Whether to align them is an open decision for the founder; do not recolor
the logo to resolve it.

## 3. Typography

No typeface has been licensed or formally adopted. These are
recommendations, and each font's license must be checked before use.

| Use | Recommendation | Reason |
|---|---|---|
| Headings and interface | A geometric or neo-grotesque sans-serif, for example Inter or IBM Plex Sans | Precise, neutral, highly legible |
| Technical data and code | A monospaced face with clear numerals, for example JetBrains Mono or IBM Plex Mono | Unambiguous figures and alignment in tables |
| Fallback | The system sans-serif and monospace stacks | No loading cost; consistent on every platform |

Guidance:

- Use at most two families: one sans-serif, one monospace.
- Prefer tabular numerals wherever numbers are compared.
- Set units with a space after the number (`12.5 mm`) and never italicize
  unit symbols.
- Sentence case for headings. Capitals only for short labels.
- GitHub renders READMEs in its own fonts; typography choices do not apply
  there.

## 4. Logo

### Files

| File | Description |
|---|---|
| `profile/assets/liem-logo.png` | Primary mark. PNG, 1254 × 1254 px, transparent background |

No vector (SVG) source has been supplied. When one is, store it beside the
PNG as `profile/assets/liem-logo.svg` and prefer it wherever vectors are
supported. Do not create a vector by automatic tracing and present it as the
official logo.

### Use

- Use the logo file as supplied. Do not redraw, recolor, rotate, stretch,
  crop, outline, or add effects such as shadows and glows.
- **Clear space:** keep a margin of at least one quarter of the logo's width
  free of text and other graphics on every side.
- **Minimum size:** 32 px wide on screen. Below that the lattice detail
  closes up.
- **Backgrounds:** the mark is designed for the dark brand backgrounds, where
  it is at its best. Its background is transparent, so it also appears on
  light surfaces such as GitHub's light theme; there it is legible as a
  shape but has low contrast, so avoid small sizes on light backgrounds.
- Do not place the logo on photographs, gradients, or busy patterns.
- Do not combine the logo with another organization's mark in a way that
  suggests a partnership or endorsement.
- Always provide alternative text: "LIEM AI logo".

## 5. Visual principles

The intended character is premium, minimalist, futuristic, industrial, and
mathematically precise.

1. **Precision over decoration.** Every line and element has a reason.
   Alignment is exact and spacing follows a consistent scale.
2. **Geometry as language.** Isometric forms, lattices, grids, and nodes
   reflect the subject matter: structure, geometry, and connection.
3. **Restraint.** Dark, calm surfaces; one accent; generous empty space.
4. **Technical honesty.** Diagrams show real structure. No decorative charts,
   invented data, or imagery that implies capabilities that do not exist.
5. **Industrial clarity.** Information is readable at a glance, as on a good
   engineering drawing: clear hierarchy, labelled units, no ambiguity.

Avoid: stock imagery of robots or glowing brains, heavy gradients, neon
overload, and ornamental effects without meaning.

## 6. Tone of voice

LIEM AI speaks like a careful engineer: exact, calm, and direct.

| We are | We are not |
|---|---|
| Precise | Vague or inflated |
| Confident about what is known | Confident about what is not |
| Plain-spoken | Jargon-heavy for effect |
| Evidence-led | Promotional |
| Respectful of the engineer's judgment | Suggesting that engineers are replaced |

Rules for all public writing:

- State what exists and what is planned, and never blur the two. LIEM AI is
  in research and development and has no released models or products.
- Make no claim about performance, customers, partnerships, funding, or
  results that cannot be verified. Publish numbers only when measured under
  documented conditions.
- State limitations alongside capabilities.
- Prefer concrete terms: "checks dimensional consistency" rather than
  "revolutionizes engineering".
- Avoid superlatives and hype words such as "revolutionary",
  "game-changing", and "world's first".

## 7. Use on GitHub

- GitHub removes custom styles from Markdown, so brand backgrounds cannot be
  applied to a README. The profile is designed to read well on GitHub's own
  light and dark themes.
- Do not hard-code text colors in READMEs.
- Leave Mermaid diagrams unthemed so GitHub adapts them to the reader's
  theme.
- Use relative paths for images stored in the repository.
- Do not add badges that imply a build, release, or capability that does not
  exist.

## 8. Open brand decisions

| Decision | Status |
|---|---|
| Vector (SVG) master of the logo | Not yet supplied |
| Alignment of the logo teal with the accent color | Open |
| Light-background and single-color logo variants | Not yet defined |
| Wordmark and logo lockup with the name | Not yet defined |
| Licensed typefaces | Not yet chosen |
| Interface status colors | Not yet defined |
| Trademark status | Not stated; founder and counsel to determine |
