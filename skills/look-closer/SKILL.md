---
name: look-closer
version: 2.0.0
description: Rebuild a UI so it actually matches a reference image after a first attempt was wrong. Use when the user says "look closer", says it doesn't match the inspo/reference, points at a gap, padding, icon, color, or element, or shares a screenshot of a shipped UI that is visibly broken (overflow, escaping content, duplicate or wrong components). Forces a structure-first, measured, element-by-element comparison and a rendered side-by-side check instead of a "close enough" verdict.
---

# Look Closer

## Purpose

A UI was built from a reference and the user can see it is wrong. A previous pass probably already said "matches" or "tiny difference". That verdict was wrong. Redo the comparison at the level of detail the user sees, fix every difference in one pass, and prove it with a rendered side-by-side.

## The one big idea

**The reference is a spec for structure, not only for style.**

Most failed attempts do not fail on pixels. They fail because the agent mapped its own data model or the request wording onto the UI and treated the reference as a vibe. Examples of what that produces: a list *group* rendered as a status row with a chevron, a second duplicate card, an "In Progress" label where the reference shows a small status circle per row. Styling the wrong component well is wasted work.

So work in this order and do not skip ahead: **structure, slots, variants and states, geometry, type and color, icons, motion.**

## Rules

1. Never say "matches", "tiny", "near identical", or "close enough" before finishing the procedure. The complaint is evidence you missed something. Assume the diff is bigger than you think.
2. The reference wins. If it lacks an element, remove it. If it has one, add it. Do not keep extras (a chevron, an X, a status label, a second card) unless the user explicitly asked for them. Requested additions get fitted into the reference's layout rules, not bolted on.
3. Look at the reference image again. Do not work from your earlier description of it.
4. Measure, do not eyeball. Gaps, insets, radii, sizes, and colors are numbers.
5. Fix the whole list in one pass. The user wrote "look closer" because one-fix-per-round is the problem.
6. Check the actual rendered result at the actual state. Code review is not verification.

## Procedure

### 0. Find both images

- Reference: look in the conversation attachments first, then saved files (names like `*-ref.png`, `inspo`, `reference`) near the component or in the project. Past attempts missed the reference by searching only saved files. If it truly is not there, ask. Never compare against a recollection.
- Result: render the real component and screenshot it at the same viewport width and device scale as the reference. If the user attached a screenshot of the shipped result, use that to see the bug, then reproduce it yourself.
- Open both at full size and zoom into every region (2x to 4x). Use the helper in step 6 to crop identical regions of both.

### 1. Structure pass (before any styling)

Answer these in plain words for the reference, then for the result:

- What are the components? (card, group header, row, bubble, label, button, footer) How many of each? Which contain which?
- What is repeated, and what is the repeating unit?
- Is anything in the result that the reference does not have? (extra chevron, extra card, collapsed empty duplicate, status text in a header, X button, skeleton rows)
- Is anything in the reference that the result lacks?
- Is a group header in the reference a quiet label (small tinted chip + muted name) while the result made it a full row with status and chevron? Group, row, and header are different components; match the right one.

Fix the structure first. If the structure is wrong, stop comparing paddings.

### 2. Slot map

For every slot in the reference, record what fills it and what fills the same slot in the result. Do not move data between slots.

| Slot | Reference | Result | Diff |
|---|---|---|---|
| Row line 1 left | title, primary color, bold when unread | | |
| Row line 2 left | status icon + status text (muted, or purple for "Export ready") | | |
| Row trailing top | age ("4h") or dots on hover | | |
| Row trailing bottom | environment icon + status circle | | |
| Group header | small green chip "MO" + muted name, nothing else | | |

Typical slot mistakes: status text promoted into a header, per-row status circle replaced by one text label, age replaced by "Just now" in a different slot, trailing icons dropped.

### 3. Variant and state matrix

Repeated items come in variants. List every variant the reference shows and check each one:

- default, selected or hover (lighter rounded background), unread (bold title), loading, error or needs-attention, ready or done
- per variant: title weight and color, meta line icon and color, trailing icons, row background
- for controls: primary vs secondary, hover, focus, disabled, loading
- for text selection or highlight: translucent tint with accent text vs solid fill with white text, radius, padding. No native blue `::selection`, focus ring, or spellcheck underline leaking through on any surface.

Open every collapsible, dropdown, and popover. Inspect the opened state with long realistic content.

### 4. Element inventory with measurements

For every visible element record reference value, result value, and the diff:

- **Presence and count**: items, cards, rows. Look for duplicates and empty shells.
- **Slot and side**: left/right, top/bottom, anchored to what.
- **Content edges**: find the left and right content lines of the reference. Title, bars, buttons, and header actions must all land on them. Measure left and right insets separately (usually equal). Full-width children must fill the content box exactly. Header actions sit flush to the right edge. Body text wraps at the content width, not a stray narrower `max-width`.
- **Spacing**: padding on four sides, gap between every stacked or adjacent pair, margin to neighbors.
- **Width budget**: which element gets the flexible space. Primary text should not truncate ("Working ...") when the reference shows the full name in the same width. Trailing items are fixed, text flexes.
- **Shape**: width, height, radius, border width and color, background, shadow.
- **Typography**: size, weight, line-height, case, exact characters and punctuation, color or opacity.
- **Color treatment**: not just hue. Fill opacity (solid vs translucent tint), text color inside the fill, border. Sample pixels from the reference with the helper.
- **Icons**: the exact glyph, not the category. Direction and orientation (right vs left, flipped, rotated), corner style (sharp vs curved), arrowhead, stroke weight, size against adjacent text, opacity, icon-to-label gap. Zoom to 4x on the reference icon. Reuse the real icon from the product's icon set or the reference asset. Never substitute a "similar" one.
- **Control weight**: button height, label color and weight, border contrast, fill vs card. Right width but dimmer or shorter is still wrong.
- **Small labels and captions**: which edge they anchor to, vertical gap to the element below, size, gray level.
- **Component variant**: sender vs receiver bubble, accent vs neutral fill, etc.
- **Containment**: every child sits inside its container, text never crosses a border, footers live inside the card, code or preview blocks scroll internally.
- **Motion**: which animation, duration, easing, trigger. If the product already has it (a loader from login buttons), find it and reuse it.
- **Neighbors**: what the card docks to, what peeks in below (skeleton rows, a second card).

### 5. Fix everything in the tables

Remove extras, swap wrong components, put data in the right slots, correct insets and gaps to the measured numbers, reuse existing components and animations, fix the cause of overflow (container width, `min-width: 0`, `overflow`, flex and grid sizing) rather than the symptom.

Render with fixture content equal to the reference's content (same titles, statuses, counts) so the comparison is like for like. Then also render a stress case (long names, many rows) to check truncation and containment.

### 6. Verify with a rendered comparison

Use the helper (needs only Pillow). Resolve the script path from this skill's directory:

```bash
python3 -I scripts/compare.py sbs REF.png RESULT.png OUT_DIR --width 900
python3 -I scripts/compare.py sbs REF.png RESULT.png OUT_DIR --crop 0,0,0.5,0.3 --zoom 3
python3 -I scripts/compare.py probe REF.png 90,73 1165,229
```

`sbs` writes `side_by_side.png`, `overlay.png` (ghosting shows misalignment), and `diff.png` (only meaningful for the same crop of the same content). Open them with the image viewer and look.

Then:

1. Re-run the whole inventory against the new render, not only the rows you touched. Confirm old diffs are really gone and nothing new broke (an icon fixed in shape but now mirrored, a bubble still the wrong color).
2. Capture every state: default, selected or hover, unread, error, and every opened collapsible.
3. For overflow bugs, also check containment in code, e.g. in Playwright flag any child whose bounding box leaves its parent and any element with `scrollWidth > clientWidth`.
4. Check motion actually runs, not just the first frame. If you cannot verify it, say so.
5. Play the user: scan the result for 5 seconds, then name the first five things you would complain about. If you can name any, go back to step 5.

### 7. Report

Short and honest:

```
Compared against <reference>. Found N differences:
1. <component/slot>: was <X>, reference is <Y>. Fixed.
2. ...
Not matched / needs your call: <item or "none">
Verified: <states captured>. Side-by-side: <path>
```

Do not minimize. State the diffs and fixes. Do not report "sent to team" or "done" without having looked at the render.

## No reference? Audit the shipped screenshot

When the user only shares a screenshot of something broken, run the same discipline:

1. Look at the whole screenshot, not the region you last edited. List every visible defect in plain words before touching code.
2. Reproduce it in the real state (opened collapsible, long content, narrow and wide viewports).
3. Fix the cause, re-screenshot every state, confirm the container holds all its content.

## Failure catalog (real cases, use as a checklist)

| Case | What shipped | What the reference had |
|---|---|---|
| Reconnecting card | pulsing dot left, X at right, loose title gap | dot-grid loader in the right slot (same animation as login buttons), tight gap, same card width |
| Text selection | native blue with spellcheck squiggles, then solid orange with white text | translucent orange tint, orange text, small radius, on every surface (transcript, bubbles, composer) |
| Update card | actions inset from right edge, early text wrap, dim short button, skeleton row peeking out | everything on shared left and right content edges, button exactly full width, white label, no neighbor leaking |
| "Steer" bubble | curved arrow, then left-pointing arrow, dark neutral bubble | sharp right-angle arrow pointing right, accent-blue bubble with white text, label aligned to the bubble |
| Report dialog | card narrower than its content; inputs, text, preview, footer spilled out; collapsible never opened | everything contained, preview scrolls inside the card |
| Project list | group rendered as a status row (big gray "WO" chip, truncated bold name, "In Progress", chevron), duplicate collapsed card, per-row status label | small green chip + muted full name only, rows with title, meta line, age, environment icon and status circle, selected and unread variants |

## Anti-patterns

- Answering "how big is the difference?" with a vibe instead of a table.
- Fixing only the thing the user named last.
- Matching the accent hue and calling the color done while fill opacity and text color differ.
- Styling one surface and leaving others on browser defaults.
- Swapping in a lookalike icon or the nearest existing component variant.
- Replacing a wrong icon with a different wrong one without zooming into the reference.
- Keeping a teammate's or earlier agent's additions the reference does not have.
- Mapping your data model onto the UI (group status, chevrons, labels) instead of the reference's structure.
- Fixing one row, screenshotting only that row, and reporting done.
- Comparing screenshots at different widths or device scales, or with different content.
- Shipping a dialog, popover, or collapsible without opening it in the real state.
- Judging layout from code or a cropped screenshot.
- Reporting success without rendering.
