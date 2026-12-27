# Example: A Bicycle Repair Shop

**Constructed example.** The shop is invented to show reasoning. Do not reuse its expression.

## Context

A one-person repair shop in a city wants more weekday bookings. Existing page: large lifestyle photo, "Ride with confidence", and a contact form.

## Evidence

| Belief | Level |
| --- | --- |
| Most visitors come from map search on a phone | Observed (owner's map statistics) |
| Callers ask price and "can I have it back by Friday?" | Observed (owner's account) |
| Fear of being upsold stops some people | Hypothesis; check by asking ten customers |

## Problem

People arrive with a broken bicycle and two questions. The page answers neither and asks them to write a message.

## Options considered

1. **Brand story opening.** Good for selling custom builds. Here it delays the answer.
2. **Online booking engine.** Convenient, but it costs money and the owner's hours change with the weather.
3. **Price list and turnaround first, with call and message actions.** Plain, immediate, easy to keep current.

## Decision and rationale

Option 3. The organising idea is the **repair ticket** the shop ties to every handlebar: job, price, ready-by day. It is already the shop's real document, and its three fields are the visitor's three questions.

- **Structure:** direct offer. The first screen states the trade, the district, today's turnaround, and a call button.
- **Form:** the prices are a table, because people compare a row, not a card.
- **Type:** one sturdy sans with tabular figures, because prices must align. No typewriter face; that would imitate a ticket instead of using its logic.
- **Color:** the manila of the real tags appears only on the ready-by line. Used as a page background it would become the cream default.
- **Motion:** none. Nothing changes state.
- **Anti-upsell line:** "I call before doing anything not on your ticket." Used only because the owner confirmed it is true.

## Trade-offs and risks

Published prices need upkeep and may lose an odd customer. The turnaround line is harmful if stale, so it is written as a usual range with a fallback to "call for today's wait".

## Constitutional principles applied

Reason before implementation; evidence over opinion; originality over imitation; every recommendation explains why.

## Review findings

- *Refine:* on a 320px screen the price column wrapped. Shortened job names rather than shrinking the type.
- *Reconsider:* the first draft had three cards for "Fast, Fair, Local". They answered no question and were removed.

## What would change the decision

If the same owner sold hand-built frames at a high price, visitors would be choosing, not fixing. The argument would become a case: one frame from measurement to first ride, with images leading and price in context.
