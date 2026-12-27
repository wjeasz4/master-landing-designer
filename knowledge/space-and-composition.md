# Space and Composition

**Read when** setting the grid, section rhythm, density, or responsive behavior.

## Why this principle exists

Proximity tells people what belongs together before they read. Composition then sets the pace: where to slow down, where to compare, where to act.

## When to use it

Once content is ranked and roughly the right length. Compose with real text and real images.

## When not to use it

Do not break a grid to look original when the content is a comparison. Tables, prices, and specifications need alignment more than surprise.

## Trade-offs

Generous space gives emphasis and costs scrolling. Density gives overview and asks for commitment. Asymmetry adds energy and takes more work to hold together on small screens.

## Psychological effect

- **Established evidence:** items placed close together are perceived as a group (Gestalt proximity).
- **Observed evidence:** familiar layouts rate as more appealing at a glance, and high complexity rates lower ([S1](../references/sources.md#s1)). Unfamiliar structure therefore has a price; spend it where it explains something.

## Common beginner mistakes

- The same padding above and below every section, so nothing is related and nothing is a break.
- Every idea in a rounded card with the same shadow; cards inside cards.
- Three equal columns because three fits, not because there are three equal things.
- A bento grid whose cell sizes do not reflect importance.

## Expert observations

- The space inside a group must be clearly smaller than the space around it. Most "messy" pages fail only this.
- One section that departs from the rhythm creates a focal point. Four of them create noise.
- Optical alignment beats numeric alignment for quotes, icons, and large type.

## Decision heuristics

- Match form to content: sequence → steps; comparison → table; one strong fact → a line of large type; many small facts → a list; how it works → a picture of it working.
- Use a card only when the item is a separate object that can be opened, moved, or chosen.
- Use a small spacing scale and let the jump between "within" and "between" be at least double.
- Design 320–390px and 1440px, then check the widths in between where the layout actually changes. Prefer container queries when a component appears in several widths.
- Use logical properties (`margin-inline`, `padding-block`) if a right-to-left language is possible.

## Review signals

No horizontal scroll at 320px. Section roles are recognisable from a thumbnail. Removing all borders and shadows does not destroy the grouping.
