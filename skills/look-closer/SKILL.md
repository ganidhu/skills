---
name: look-closer
version: 1.0.0
description: Re-compare a UI implementation against a reference image when the user says it doesn't match, "look closer", or points out a gap, spacing, or element difference. Forces a measured, element-by-element diff instead of a "close enough" verdict. Use when the user shares an inspo/reference screenshot next to a bad result, or a screenshot of a shipped UI that is visibly broken (overflow, clipped or escaping content, collapsibles and dialogs that don't contain their children).
---

# Look Closer

## Purpose

The user has a reference (inspo) image and an implementation that is not faithful to it. A previous pass already declared it "matches" or "tiny difference". That verdict was wrong. Redo the comparison at the level of detail the user is seeing.

## Why this skill exists

Typical failure: the agent glances at both images, sees the same card, same width, same text, and says "near identical". Meanwhile the user sees:

- an extra element that is not in the reference (a close X, a badge)
- a different element in the same slot (pulsing dot where the reference has a dot-grid loader)
- an element on the wrong side (left vs right)
- vertical gaps that are visibly looser than the reference (title to subtext)
- reference details copied from memory instead of from the image
- the right hue but the wrong color treatment: a solid orange fill with white text where the reference is a translucent orange tint with orange text
- browser or OS defaults leaking through (native blue `::selection`, spellcheck squiggles) because the custom state was never styled
- inner padding that is not symmetric, or children that don't share the card's content edges (a button a few px narrower than the content box, header actions inset from the right edge, body text wrapping early because of a stray max-width)
- a lookalike icon: curved arrow where the reference has a right-angle arrow, wrong stroke weight, size, or icon-to-label gap
- the wrong variant of a component: a dark neutral message bubble where the reference is the accent-blue bubble with white text
- a dialog whose border is narrower than its own content: inputs, description text, code preview and footer buttons spill past the card edge while the card background stops short
- a collapsible or expandable region (e.g. "Preview what will be sent") shipped without ever being opened, so its overflow, scroll and sizing were never seen
- a "fix" that swaps one wrong icon for another (curved arrow became a left-pointing arrow where the reference points right) while the bubble color stayed wrong
- a small label (e.g. "Steer") whose right edge, gap above the bubble, size or gray level differs from the reference
- a requested addition (snooze icon, extra action) dropped in without being fitted to the reference's layout grid
- a state (selection, hover, focus, active, disabled) judged from one screenshot of the resting UI

Matching overall size and copy is not matching the design.

## Rules

1. **Never say "matches", "tiny", "near identical", or "close enough" before completing the checklist below.** The user's complaint is evidence you missed something. Assume the diff is larger than you think.
2. **Treat the reference as source of truth.** If the reference lacks an element, remove it. If it has one, add it. Do not keep extras "because the team added them" unless the user said so.
3. **Read the reference image itself, not your earlier description of it.** Open the file again and inspect it.
4. **Measure, do not eyeball.** Gaps, padding, radii, and font sizes are numbers.
5. **Do the whole list in one pass.** The user has said "look closer" because they are tired of one-fix-per-round.

## Procedure

### 1. Get both images side by side

- Locate the reference (inspo) and the current result. If the result is only in code, render and screenshot it at the same viewport and device scale as the reference.
- If either image is missing, ask for it. Do not compare against a recollection.
- Crop both to the same region and zoom in (2x-4x) on each sub-area.

### 2. Build the element inventory

List every visible element in the reference, then every one in the result. For each, record:

| Element | Reference | Result | Diff |
|---|---|---|---|

Cover at minimum:

- **Presence**: anything in one but not the other (icons, close buttons, dots, dividers, shadows, stacked cards)
- **Slot and side**: where each element sits (left/right, top/bottom, aligned to what)
- **Type**: static dot vs animated loader vs icon vs text. Name the exact component or animation if the codebase already has it (e.g. the loading grid used on login buttons).
- **Copy**: exact characters, casing, punctuation
- **Typography**: size, weight, color/opacity, line-height
- **Spacing**: padding on all four sides, gap between each pair of stacked or adjacent items, margin to neighbors (toolbar, screen edge)
- **Shape**: width, height, radius, border color and width, background, shadow
- **Icons**: identify the exact glyph, not the category. Direction and orientation (pointing right vs left, flipped or rotated), corner style (sharp vs curved), arrowhead shape, stroke weight, size relative to adjacent text, color/opacity, and the gap between icon and label. Zoom to 4x on the icon. Find the real icon in the product's icon set or the reference asset and reuse it; never substitute a "similar" icon from a library.
- **Component variant**: which variant of the component is shown (sender vs receiver bubble, primary vs secondary button, accent vs neutral fill). Match fill color, text color, radius and padding of that variant.
- **Small labels and captions**: where they anchor (their right or left edge vs the element below), vertical gap to that element, font size, and gray level.
- **Containment**: every child's box sits inside its container's box. Text never crosses a border, footers and action rows live inside the card, code/preview blocks scroll or wrap internally instead of widening the parent, and the container's background and border cover all its content.
- **Expandable regions**: open every collapsible, accordion, dropdown and popover and inspect the opened state at the real viewport size, with realistic long content (long JSON, long strings, many rows).
- **Content edges**: find the card's left and right content edges in the reference (title left, button left/right, progress bar, header action right). Every child should land on those same two lines. Measure left inset and right inset separately; they should usually be equal. Check that full-width children (buttons, bars, inputs) fill the content box exactly, that header actions sit flush to the right edge, and that body text wraps at the content width, not a narrower one.
- **Control weight**: button height, label color and weight, border contrast, background vs card, radius. A button that is the right width but dimmer, shorter, or lower-contrast is still wrong.
- **Color treatment**: not just the hue. Record fill opacity (solid vs translucent tint), text color inside the fill (white vs accent), border, and how it sits on light/dark backgrounds. Sample actual pixel values from the reference.
- **States**: selection, hover, focus, active, disabled, loading, error. Check every state the reference shows, and any the user's screenshot implies. Confirm no native default (blue selection highlight, focus ring, spellcheck underline, scrollbar) is showing where the reference has custom styling.
- **Highlight/selection details**: corner radius, horizontal and vertical padding of the highlight, whether adjacent highlights merge, and whether the highlight covers the same character span.
- **Motion**: what animates, which animation, duration/easing, what triggers it
- **Neighbors**: elements above/below that affect position (the toolbar the card docks to, a second card underneath)

When the user asked for extra elements beyond the reference (e.g. a snooze action), keep the reference's layout rules and fit the additions into them: same content edges, same gaps, same control sizing. Additions are not an excuse to loosen the grid.

### 3. Rank and measure the diffs

For every row with a diff, write the actual numbers: `title→subtext gap: ref ~4px, result ~10px`. Use pixel measurement on the screenshots or computed styles in the DOM. Order by how visible the diff is.

### 4. Reuse before inventing

If the reference shows an animation or component that already exists in the product (loader from login buttons, existing icon set, existing spacing tokens), find it with search and reuse it. Do not approximate it.

### 5. Fix everything in the table

Apply all fixes together. Remove extras, swap wrong elements, correct slots, tighten gaps to the measured values, reuse the existing animation.

### 6. Verify visually

Every fix is a chance to get a different thing wrong. After each change, re-run the full inventory, not only the row you just touched. Confirm the previous diffs are actually gone (a bubble that was dark gray is now the reference blue) and that nothing new broke (an icon fixed in shape but now mirrored).

- Re-render at the same viewport and scale and screenshot.
- Put reference and result next to each other (or overlay at 50% opacity) and compare each row of the inventory again.
- Check the animation actually runs, not just the first frame.
- If any row still differs, go back to step 5. Do not report until every row is resolved or explicitly flagged.

## No reference? Audit the shipped screenshot

Sometimes the user shares only a screenshot of something that shipped broken. Run the same discipline without a reference:

1. Look at the whole screenshot, not the region you last edited. Name every visual defect you can see, in plain words, before touching code.
2. Reproduce it: render the real component in the real state (collapsible open, long content, narrow and wide viewports) and screenshot it.
3. Check containment programmatically, not by eye. For example in Playwright, flag any element whose bounding box leaves its parent's, and any element with `scrollWidth > clientWidth`:

```js
const bad = await page.evaluate(() => {
  const out = [];
  for (const el of document.querySelectorAll('[role=dialog] *')) {
    const p = el.parentElement.getBoundingClientRect();
    const r = el.getBoundingClientRect();
    if (r.width && (r.left < p.left - 1 || r.right > p.right + 1)) out.push(el.tagName + '.' + el.className);
  }
  return out;
});
```

4. Fix the cause (container width, `min-width: 0`, `overflow`, flex/grid sizing, `max-width` on the dialog and its children), not the symptom.
5. Re-screenshot every state, including the opened collapsible, and confirm the container now holds everything.

## Report format

Keep it short and honest:

```
Compared against <reference file>. Found N differences:
1. <element>: was <X>, reference is <Y>. Fixed.
2. ...
Still different / needs your call: <item, or "none">
Screenshot: <path>
```

Do not minimize ("tiny", "minor"). State the diffs and the fixes.

## Anti-patterns

- Answering "how big is the difference?" with a vibe instead of a table
- Fixing only the one thing the user named last, leaving other diffs for the next round
- Keeping a teammate's or earlier agent's additions that the reference does not have
- Comparing screenshots at different widths or device scales
- Fixing one row, screenshotting only that row, and reporting done while other known diffs persist
- Replacing a wrong icon with a different wrong icon (wrong direction, wrong corner) without zooming in on the reference first
- Shipping a dialog, popover or collapsible without opening it and screenshotting the real state
- Judging layout from code or a cropped screenshot instead of the whole component
- Swapping in a lookalike icon (curved vs right-angle arrow) because it "means the same thing"
- Reusing the nearest existing component variant instead of the one in the reference
- Adding a user-requested element (snooze, dismiss, extra action) and leaving the rest of the layout at its own padding instead of re-fitting it to the reference grid
- Leaving neighbors from the old UI (skeleton rows, second cards) peeking in where the reference shows none
- Matching the accent hue and calling the color done while fill opacity and text color differ
- Styling one surface (e.g. the transcript) and leaving others (chat bubbles, composer input) on browser defaults
- Declaring success from code review without rendering
- Delegating the fix and reporting "sent to team" without having checked the result against the reference
