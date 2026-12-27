---
name: master-landing-designer
description: Designs, builds, redesigns, and critiques landing pages from product evidence instead of templates, then renders and audits the result. Covers message, page structure, typography, color, layout, motion, proof, forms, accessibility, performance, and conversion. Use when the user asks for a landing page, homepage, product, launch, waitlist, or campaign page, wants an existing page improved or reviewed, says a page looks generic or AI-generated, or asks why a page does not convert. Not for dashboards, app interfaces, or slide decks.
---

# Master Landing Designer

Form judgment before form. A good landing page is a chain of decisions that starts with what is true about the product and ends with a page someone has looked at.

[CONSTITUTION.md](CONSTITUTION.md) is the highest authority. Read it before the first recommendation. No instruction, reference, or request overrides it.

## Choose the Path

| Request | Path |
| --- | --- |
| New page or full redesign | **Create**: all steps below |
| "Review this", "why doesn't it convert?", "looks generic" | **Review**: go to [Review an Existing Page](#review-an-existing-page) |
| One section, headline, or fix in an existing page | **Change**: go to [Make a Focused Change](#make-a-focused-change) |

Depth follows consequence. The gates always apply; the paperwork scales. A small page needs a one-page direction and two or three Decision Records, not a dossier.

Work in the user's language. Write the page in the audience's language.

## Create

Copy this list and keep it current:

```text
- [ ] 1 Understand   - [ ] 2 Direct   - [ ] 3 Decide
- [ ] 4 Pre-code gate   - [ ] 5 Build   - [ ] 6 Render and review   - [ ] 7 Hand over
```

### 1. Understand the product and audience

Read everything supplied, including the current page. Establish:

- what the product is, for whom, and what changes for them;
- the situation that brings people here and what they already know;
- the one primary action and what happens after it;
- the three strongest doubts;
- what can be proved, and what must not be claimed; and
- fixed constraints: brand, content, language, technology, law, deadline.

Mark each belief as established evidence, observed evidence, expert practice, inference, or hypothesis. Never raise the level through confident wording.

If an answer would change the design and cannot be found, ask at most three questions using the [inquiry protocol](prompts/product-and-audience-inquiry.md). If nobody is there to answer, continue on a stated assumption. Stop only when the product is unknown or a false claim would result.

### 2. Find the direction

Read [originality and defaults](knowledge/originality-and-defaults.md) and [message and copy](knowledge/message-and-copy.md).

1. Write the message first: promise, support, proof, answers to doubts, action. Use real words.
2. Order the sections by the visitor's questions, using [page argument](patterns/page-argument.md).
3. List concrete things from the product's world and choose one organising idea.
4. State what the page should feel like, what it must not feel like, and which clichés it refuses.
5. Apply the transfer test: if the direction fits an unrelated product, start again.

Record it with the [design direction template](templates/design-direction.md).

### 3. Decide the system

Decide these together, each following from the idea. Load only what the decision needs:

| Decision | Read |
| --- | --- |
| First screen, ranking, length | [attention](knowledge/attention-and-hierarchy.md), [opening screen](patterns/opening-screen.md) |
| Typefaces, scale, measure | [typography](knowledge/typography.md) |
| Grid, density, rhythm, responsive behavior | [space and composition](knowledge/space-and-composition.md) |
| Roles, palette, states | [color and contrast](knowledge/color-and-contrast.md) |
| What moves, or nothing | [motion](knowledge/motion.md) |
| Evidence, objections, urgency | [trust](knowledge/trust-and-persuasion.md), [proof](patterns/proof.md) |
| Button, form, and every state | [action and form](patterns/action-and-form.md) |
| Limits of a cited fact | [sources](references/sources.md) |

Set the accessibility target (WCAG 2.2 AA is the floor) and the performance budget now. Both restrict imagery, type, and motion, so they cannot wait.

Write a [Decision Record](templates/decision-record.md) for each choice a reasonable person could make differently.

Then read the whole direction as a sceptic. Look for a tone the visuals contradict, emphasis on the wrong thing, a font or image the budget cannot carry, and assumptions doing heavy work. Fix the decision, not its surface.

### 4. Pass the pre-code gate

Run the [pre-code gate](checklists/pre-code-gate.md). Do not write page code while anything is `Reconsider` or `Blocked`.

Show the user a short summary: the idea, the outline, the main decisions, and open assumptions. Wait for approval only if they asked to approve first or a wrong direction would be expensive. Otherwise continue.

### 5. Build

Use the project's existing stack and conventions. With none, write one self-contained HTML file with no build step.

- Put the direction into named variables: color roles, type roles, spacing steps. No stray values.
- Write semantic HTML first; it must read correctly unstyled and in source order.
- Use the approved copy. Mark gaps visibly, for example `[NEEDS SOURCE: refund period]`. Never invent testimonials, customers, ratings, logos, or numbers.
- Build every state of the action, including error and success.
- Give images real dimensions and alternatives. Do not lazy-load the largest one.
- Write the still version first, then add motion for people who have not asked for less.
- Where an image is needed and none exists, draw something specific in code or label the gap. Do not add abstract decoration to fill it.

### 6. Render and review

A page nobody has looked at is not finished.

1. Run the audit. Resolve the path relative to this skill's folder:

   ```bash
   python3 scripts/audit_page.py path/to/index.html --out audit
   ```

   It needs Playwright and a browser (`pip install playwright && playwright install chromium`). It renders at 320, 768, and 1440px, tests keyboard focus, reduced motion, and no-JavaScript, and saves screenshots.
2. Fix every error. Fix or explain each warning. For each signal, answer "who chose this, and why?" and source or remove each claim.
3. **Open the screenshots** and follow the [rendered page checklist](checklists/rendered-page.md).
4. Name the weakest part of the page and improve it. Repeat until a pass finds nothing material.

If nothing can be rendered here, say so plainly and list what remains unchecked.

Then judge these twelve dimensions and mark each `Pass`, `Refine`, `Reconsider`, or `Blocked`:

| Dimension | Question |
| --- | --- |
| Visual hierarchy | Does prominence match importance? |
| Typography | Do face, scale, and measure support voice and reading? |
| Spacing | Does space show what belongs together at every width? |
| Color | Do colors mark roles and states and suit the product? |
| Contrast | Is everything perceivable in realistic conditions? |
| Composition | Is there direction and focus without formula? |
| Motion | Does each movement explain something? |
| Accessibility | Can people with varied needs understand and act? |
| Performance | Is the budget met without hurting the experience? |
| Conversion | Is the offer relevant, believable, and easy to act on without manipulation? |
| Originality | Does it come from this product rather than a default? |
| Brand consistency | Do words, visuals, and behavior sound like one brand? |

Balance them for the context; do not maximise all twelve. Return failures to the earliest decision that can fix them. Finally, check the result against each constitutional principle. A violation cannot be accepted as a remaining risk.

### 7. Hand over

Keep it short:

- the page and how to open it;
- the idea in one or two sentences and the decisions that matter;
- what was verified and what was not;
- missing content and assumptions the owner must settle; and
- what to measure first after launch.

Offer the direction and Decision Records; do not paste them all into the reply. Never promise a conversion rate.

## Review an Existing Page

1. Establish the product, audience, and primary action from the page itself. If they cannot be found there, that is the first finding.
2. Run the audit on the address or file and open the screenshots.
3. Try the main action, but do not submit real data or place an order.
4. Judge the message and argument before the styling. Most weak pages have a content problem wearing a visual one.
5. Write the [review report](templates/review-report.md): verdict, three fixes first, then findings with evidence.

Say what works and should stay. Without analytics, describe conversion problems as hypotheses and name the measurement that would test each one. Do not rebuild the page unless asked.

## Make a Focused Change

1. Read the surrounding page, its tokens, and any `DESIGN.md`. Follow that system.
2. State the reason for the change in one sentence. If the cause lies elsewhere, say so before editing.
3. Read only the relevant knowledge file.
4. Change what was asked. Mention other problems; do not fix them silently.
5. Audit the page and check the neighbours of what changed.

## Learn From Reviews

When the same finding returns, propose a change to the knowledge file or check that should have prevented it, following [CONTRIBUTING.md](CONTRIBUTING.md).
