---
name: "concise-linear-tickets"
description: "Write or rewrite Linear tickets as short, plain-language reads that say what the change does, what is waiting on whom, and the PR status. Use for any Linear issue create or edit."
---

# Concise Linear Tickets

Use this skill every time you create a Linear issue, rewrite a Linear issue description, or are asked to "clean up", "tighten", or "make these readable".

The goal: a person reads the ticket in under 15 seconds and knows (1) what it does, (2) what is waiting on them, and (3) where the PR stands.

This skill is written to be followed literally. If you are unsure, follow the steps in order and do not skip the checks.

---

## The one-sentence rule

The FIRST sentence of every ticket says what the change does or what decision is needed, in plain words, from the point of view of the person using the product.

Good: "The frost fade at the bottom of the director view now ends at the top of the composer zone."
Bad: "PR #919 open, mergeable."
Bad: "Fix frost."

If you cannot write that first sentence from facts you actually have, STOP and go to the section "When you do not have enough facts".

---

## Step-by-step procedure

Follow these steps in order. Do not skip any.

### Step 1. Read everything first

Before writing a single word, fetch the full issue. Use `get_issue` with these fields: `title`, `description`, `attachments`. Add `relations` if the ticket mentions blockers.

Important: `list_issues` TRUNCATES long descriptions. Never rewrite from a list result. Always use `get_issue` for the full text.

Also read comments with `list_comments` if the ticket says anything like "see comment", "as discussed", or if the description is very short and the title does not explain itself.

### Step 2. Sort the facts into five buckets

Write these buckets down for yourself. Put every fact from the old ticket into exactly one bucket.

1. WHAT IT DOES: the behavior change, in user terms.
2. WHAT STAYS THE SAME: anything the change deliberately does not touch.
3. WAITING ON: who or what must act next (owner decision, a merge, a config step, a verification run).
4. STATUS LINE: PR number, open/merged, mergeable, stacking, test results.
5. AGENT NOTES: commit hashes, deploy ids, internal ids, exact error codes, env var values, review history. Machine detail that a human does not need first.

If a fact fits no bucket, it is probably noise. Drop it only if it is clearly redundant. If you are not sure, put it in AGENT NOTES. Never silently delete a fact that someone may need.

### Step 3. Choose the ticket type

Pick ONE type, then use that template below.

- BEHAVIOR CHANGE: a PR changes how the product looks or acts.
- DECISION: a human must choose between options before work starts.
- CHECK: a human must verify something live (a deploy, a key, a sign-in).
- OPS STEP: a human must do configuration steps (secrets, env vars, rebuilds).
- BUG: something is broken.

If a ticket is two types (for example behavior change plus an ops step), use BEHAVIOR CHANGE and put the ops step in a bold "Owner steps" line.

### Step 4. Write it using the template

See "Templates" below. Fill every part that applies. Delete parts that do not apply. Do not leave empty headings or placeholders.

### Step 5. Run the checklist

Go through "The final checklist" at the bottom. Every box must be true before you save.

### Step 6. Save with the right tool call

- Updating: `save_issue` with `id` and `description`. Pass only the fields you are changing. Do not touch title, status, labels, priority, or assignee unless asked.
- Creating: first call `list_issues` with `query` to check for a duplicate. Then `save_issue` with `team` and `title`.
- For small edits to a long description, use `patch` instead of resending everything.
- Use real newlines. Never write the two characters backslash-n.

### Step 7. Report back

Tell the user which tickets you changed and which facts you could not confirm. Show before and after if they ask.

---

## Templates

Copy the shape exactly. Replace the capitalized words.

### BEHAVIOR CHANGE

```
ONE OR TWO SENTENCES: what the product does now. Name the thing the user sees.
SECOND SENTENCE (optional): what stays the same.

Screenshots of X and Y are attached to this issue.

**Waiting on:** WHO or WHAT. (Only if something is waiting.)

PR #N · open, mergeable · extra status facts

>>> Agent notes

PR ganidhu/REPO#N at COMMIT. Anything machine-level.

>>>
```

### DECISION

```
**Decision needed:** one sentence stating the question.

**Today:**

* How it works right now, one bullet per fact.

**Options:**

* Option name: what it means in one line.

Where the full options doc lives, if any.
```

### CHECK

```
Check that WHAT WORKS. One sentence.

**Done so far:** what is already merged or verified.

**Not yet proven:** the exact thing that still needs a human.

**Pass looks like:** the exact observable result.

**If it fails:** the one thing to capture and where to find it.
```

### OPS STEP

```
One sentence on what this ships or enables.

**Owner steps:**

1. First step, exact name of the variable or tool.
2. Second step.
3. Third step.

PR #N · status
```

### BUG

```
What was broken, in one sentence, with a concrete example in quotes if there is one.

**Fix:** one sentence on what the change does now.

PR #N · status
```

---

## Writing rules

These are hard rules. Follow them literally.

1. Sentences are short. Aim for under 20 words. One idea per sentence.
2. Use the same word for the same thing every time. If you call it "the pill" once, never call it "the badge" later.
3. Write from the user's view. Say what they see or can do. Not what code was edited.
4. Use plain verbs: shows, hides, ends, removes, adds, fits, stops. Avoid: leverages, utilizes, refactors, enhances, streamlines, robust.
5. Say what stays the same when it matters. This answers "did this break anything?" before anyone asks.
6. Spell out internal shorthand the first time. "Quiet-hide" becomes "hides when you are at the bottom".
7. No filler openers: never begin with "This ticket", "This PR", "We need to", "Basically", "In order to".
8. No hype words: never write "seamless", "improved", "better", "enhanced", "significantly". Say the actual change.
9. Bold only the labels that name what is waiting or needed: **Waiting on:**, **Owner steps:**, **Decision needed:**, **Heads up:**, **Pass looks like:**, **If it fails:**. Do not bold anything else.
10. Put code, file paths, env vars, endpoints, and error codes in backticks.
11. Numbers and names must be copied EXACTLY from the source. Never round, never retype from memory.
12. A ticket description is 2 to 8 short lines before the Agent notes. If you are past 8, move detail to Agent notes.
13. Past or present tense for what the change does ("now shows"). Imperative for what a human must do ("Set the variable").
14. Do not repeat the title as the first sentence. The title says the topic. The first sentence says the effect.

---

## What goes where

TOP (human-readable, always visible):
- What it does.
- What stays the same, if relevant.
- Media note (screenshots or video).
- **Waiting on** or **Owner steps** or **Decision needed**.
- Status line.

AGENT NOTES (collapsed at the bottom):
- Commit hashes.
- Deploy ids.
- Exact error codes and edge cases (for example "the -1214 suffix returns 400").
- Review history ("three Devin findings fixed").
- Links to tracking tickets.
- Test counts when long.

How to write the collapsible section in Linear, exactly:

```
>>> Agent notes

Details here.

>>>
```

The opening line is `>>> Agent notes`. The closing line is `>>>` alone. Leave a blank line after the opening and before the closing.

---

## Status line format

One line, parts separated by ` · ` (space, middle dot, space).

Order: PR number, then state, then extra facts.

Examples:

- `PR #932 · open, mergeable`
- `PR #922 · open, mergeable · Mac live pass done`
- `PR #935 · open · stacked on #931 · merge order #924, then #931, then #935 · 287 tests pass`
- `PR #907 · open, unmerged`

Write `PR #N` in plain text. Linear turns it into a live pull-request link by itself. Do not paste raw URLs for PRs.

Stacking: if a PR depends on another, say "stacked on #X". If merge order matters, say "merge order #A, then #B, then #C".

---

## Screenshots, images and video

- If the issue already has attachments, DO NOT re-upload them. Mention them in one sentence: "Before and after screenshots are attached to this issue." Use the attachment titles to say what they show.
- If there is a before and an after, say so.
- If there is a video, say "A video of X is attached."
- If a ticket should have media but has none, do NOT invent placeholders in the saved description. Tell the user in your report that media is missing.
- To add new media: use `prepare_file_upload` and insert the markdown it returns. Never paste base64 or local file paths.
- Never describe what an image shows unless you have actually looked at it with `extract_images`, or the attachment title says it. Titles like "Before frost over dock" are enough to say "before and after". They are not enough to describe pixel details.

---

## Links to other issues and people

- Mention another issue by its identifier, for example GAN-254. Linear links it.
- Mentions of people with `@name` in comments NOTIFY them. In descriptions they are silent. Do not mention people unless asked.
- Only write `<user id="..." notify />` when the user explicitly asks you to ping someone.

---

## When you do not have enough facts

This is the most important section. A weak model will invent. Do not invent.

If the old ticket is only a title plus a PR number:

1. Write the first sentence by restating the TITLE in plain words as a sentence. Example: title "Media Unavailable card at clip scale" becomes "The Media Unavailable card now renders at clip scale."
2. Add the status line from the facts you have.
3. STOP there. Do not add detail you cannot see.
4. In your report to the user, say: "Written from the title only. I did not open the PR."

If you can open the PR (a connector, `get_diff`, or a link), read it and use it. Prefer the PR body and diff over guessing.

Words you may NOT add without evidence:
- Any number, percentage, count, or date not in the source.
- Any name of a person, tool, model, or service not in the source.
- Any claim that something was tested or verified.
- Any cause ("because...") not in the source.
- Any description of what a screenshot shows beyond its title.

If the title is ambiguous, keep the title's own words instead of choosing an interpretation. Example: "Linked-partner new track" is ambiguous. Write "Adds a new track as a linked partner of an existing track" and flag it in your report as an interpretation.

If two facts disagree (for example the user says "width" and the ticket says "low"), do not pick silently. Use the user's word if they gave one, and tell them about the mismatch.

---

## Worked examples

### Example 1: behavior change with screenshots

BEFORE:
```
PR ganidhu/MonChron#932 at f0dfd86a, open and mergeable. Small low chat panels show the down arrow only. Normal viewports keep counted labels and quiet-hide.
```

AFTER:
```
When the chat panel is compressed (narrow in width), the "scroll to latest" pill now shows just a down arrow, with no count label. Normal-width panels are unchanged: they keep the counted label and hide when you're at the bottom.

Screenshots of the small arrow-only panel and the normal panel are attached to this issue.

PR #932 · open, mergeable

>>> Agent notes

PR ganidhu/MonChron#932 at f0dfd86a.

>>>
```

Why it works: first sentence says what changes. Second says what does not. "Quiet-hide" is spelled out. The hash moved to Agent notes.

### Example 2: ops steps

BEFORE:
```
PR ganidhu/MonChron#907 at 51a976c2, open unmerged. CORS set and verified. Owner steps: scoped R2 token into Infisical production, Railway build variable VITE_MONCHRON_MULTIPART_IMPORT=1 plus rebuild, then contract verification.
```

AFTER:
```
Ships the build that stores media in Cloudflare R2. CORS is set and verified.

**Owner steps:**

1. Put a scoped R2 token into Infisical production.
2. Set the Railway build variable `VITE_MONCHRON_MULTIPART_IMPORT=1` and rebuild.
3. Run the contract verification.

PR #907 · open, unmerged

>>> Agent notes

PR ganidhu/MonChron#907 at 51a976c2.

>>>
```

Why it works: a run-on sentence became a numbered list in the order a human does it.

### Example 3: decision

BEFORE:
```
Options doc delivered at plans/desktop-signin-handoff-options.md (MONC-96). Today POST approve 303s straight to monchron://auth/callback with no browser page; shell failures write eprintln only. Top picks: A3 ... Owner picks direction before build.
```

AFTER:
```
**Decision needed:** pick a direction for the desktop sign-in handoff and failure pages. Nothing gets built until you choose.

**Today:**

* Approving sign-in redirects straight to `monchron://auth/callback`, with no browser page.
* Failures in the shell only print to the error log (`eprintln`).

**Top picks from the options doc:**

* A3: a browser handoff page with a manual Open button and a copy fallback.
* ...

Options doc: `plans/desktop-signin-handoff-options.md` (MONC-96).
```

Why it works: the very first words tell the reader they must act.

### Example 4: title-only legacy ticket

BEFORE:
```
On the PR #140 test server :3140 (uncommitted).
```
Title: "Media Unavailable card at clip scale"

AFTER:
```
The Media Unavailable card now renders at clip scale.

PR #140 · ready to test on its test server (:3140, uncommitted changes) · in review since Oct 19
```

Why it works: nothing was invented. The sentence restates the title. The status line keeps every real fact.

---

## Common mistakes and how to fix them

| Mistake | Fix |
|---|---|
| Starts with "PR #123 open" | Move the PR to the status line. Lead with the effect. |
| Copies the title as sentence one | Say what the user now sees or can do. |
| Uses internal shorthand | Spell it out in plain words. |
| Ten lines of detail on top | Keep 2 to 8 lines. Move the rest to Agent notes. |
| Invents a reason or test result | Delete it. Only use facts you can point to. |
| Pastes raw PR URL | Write `PR #N`. |
| Re-uploads existing screenshots | Mention them in one sentence. |
| Adds placeholders like `[screenshot here]` | Never save placeholders. Report missing media instead. |
| Rewrites from a `list_issues` result | Always re-fetch with `get_issue`. |
| Changes status, priority, or labels | Do not, unless asked. |
| Escapes newlines as backslash-n | Use real newlines. |
| Forgets the closing `>>>` | Every `>>> Agent notes` needs a closing `>>>` line. |
| Bolds whole sentences | Bold only the label words. |
| Says "improved" or "better" | Say the exact change. |
| Removes a fact because it looks boring | Move it to Agent notes. |

---

## The final checklist

Before you call `save_issue`, every line must be true.

- [ ] I fetched the full issue with `get_issue`, not just a list result.
- [ ] The first sentence says what changes or what decision is needed, in user terms.
- [ ] The first sentence is not the title and does not start with "PR".
- [ ] There are at most 8 short lines before Agent notes.
- [ ] Every fact in the saved text came from the source, a PR I read, or the user.
- [ ] Numbers, hashes, ids, and names are copied exactly.
- [ ] Anything waiting on a human is labeled with **Waiting on:**, **Owner steps:**, or **Decision needed:**.
- [ ] The status line is one line, uses ` · `, and writes `PR #N` in plain text.
- [ ] Existing screenshots and video are mentioned in one sentence, not re-uploaded.
- [ ] No placeholders, no raw URLs for PRs, no base64.
- [ ] Machine detail (hashes, deploy ids, error codes, review history) is inside `>>> Agent notes` with a closing `>>>`.
- [ ] I changed only the description, unless the user asked for more.
- [ ] Internal shorthand is spelled out.
- [ ] My report to the user lists anything I inferred or could not confirm.

If any box is false, fix it first. If you cannot fix it, tell the user exactly what is missing.

---

## Bulk work

When rewriting many tickets:

1. List the tickets with `list_issues` to get identifiers only.
2. Fetch each one with `get_issue`. Make the calls in parallel.
3. Rewrite each one using the steps above. Do not copy the same sentence across tickets.
4. Save each with its own `save_issue` call. Calls are independent, so they can run in parallel.
5. Report as a short list: which tickets changed, which were written from the title only, which are missing media, and any facts that conflicted.
6. Do not change status, priority, labels, or assignee during a bulk rewrite.

If the user asks for a before and after, show them only for the number of tickets they asked for. Do not paste all of them.

---

## Quick reference card

```
SENTENCE 1  what it does, user terms
SENTENCE 2  what stays the same (optional)
MEDIA       one sentence, only if attachments exist
ACTION      **Waiting on:** / **Owner steps:** / **Decision needed:**
STATUS      PR #N · state · extras
NOTES       >>> Agent notes ... >>>
```

Never invent. Never bury the point. Keep it short.