# Pattern: The Opening Screen

## Problem

The first screen must say what this is, for whom, and what to do next, for people who arrive knowing very different amounts.

## Context

Depends on traffic source, awareness, device, how visual the product is, and whether the brand is already known.

## Forces

Clarity against intrigue. Speed against richness. One action against several audiences. Showing the product against explaining it.

## Options

| Opening | Fits when | Weak when |
| --- | --- | --- |
| **Plain statement**: what it is and what changes | Cold traffic, unfamiliar product, several channels | The category is crowded and the statement matches every rival |
| **The product at work**: real interface, object, or result | Seeing it explains it | The product is invisible or its interface needs training |
| **Usable now**: a field, calculator, or sample | Value arrives in seconds without an account | Setup or private data is needed first |
| **The problem named**: the visitor's situation in their words | The pain is felt but the category is unknown | Visitors already compare vendors |
| **Proof first**: one striking, attributable result | A sceptical market, a strong real result | No verifiable result exists |

## Decision heuristics

- Match the promise that brought the visitor: the ad, search, or link text should be recognisable here.
- If the product can be shown in one image, show it; if not, do not substitute an abstract one.
- Default to one primary action. Add a second only for a real second intent, and make it visibly quieter.
- Let the next section be partly visible so the page is seen to continue.

## Trade-offs

A plain statement can feel ordinary. An interactive opening costs performance and testing. Problem-first can sound negative and delays naming the product.

## Contraindications

Do not use carousels, autoplay video with sound, or an entry animation that delays the headline.

## Failure modes

Headline as slogan, with the actual product named only in the page title. A screenshot too small to read. A hero that fills the screen exactly, creating a false end.

## Accessibility and performance impact

The largest element is usually here, so it sets LCP. An image should be in the HTML, sized, not lazy-loaded, and marked `fetchpriority="high"` ([S7](../references/sources.md#s7)). One `h1`. Text stays text, not part of an image.

## Review signals

- **Pass:** a stranger answers what, who, and next step after five seconds.
- **Refine:** they answer after reading the subheading.
- **Reconsider:** they describe the mood, not the product.
- **Blocked:** the promise is not supported by the product.

Principles: [attention](../knowledge/attention-and-hierarchy.md), [message](../knowledge/message-and-copy.md).
