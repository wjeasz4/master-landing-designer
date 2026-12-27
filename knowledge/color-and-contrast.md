# Color and Contrast

**Read when** building a palette, a dark theme, or checking states and legibility.

## Why this principle exists

Color assigns roles: what is background, what is text, what can be pressed, what went wrong. When it is used for mood alone, those roles blur.

## When to use it

After type and spacing establish structure, so color reinforces an order that already works.

## When not to use it

Do not invent a palette when the brand has one. Extend it with missing roles instead. Do not use color as the only carrier of any meaning.

## Trade-offs

A single accent is clear and can feel sparse. A wide palette is expressive and makes "clickable" harder to learn. Dark surfaces suit media and low light but make long reading and image matching harder.

## Psychological effect

- **Expert practice:** scarcity makes an accent effective. The tenth accented item is wallpaper.
- **Weak evidence:** fixed meanings such as "blue means trust". They vary with culture and category; do not use them as rationale.

## Common beginner mistakes

- A purple-to-blue gradient nobody chose.
- Its replacement: cream background, serif headline, terracotta accent; or near-black with one acid accent. Both are now defaults too ([S8](../references/sources.md#s8)).
- Light grey body text that looks refined on the designer's screen.
- Designing only the resting state, leaving hover, focus, error, and disabled to chance.

## Expert observations

- Neutrals set the temperature of a page more than the accent does. Tint them deliberately or keep them truly neutral.
- Equal steps in HSL do not look equal. OKLCH lightness is closer to perception and makes ramps and dark themes easier to control.
- Text over photography fails at some crop. Put a solid or strongly dimmed area behind it instead of trusting the image.

## Decision heuristics

- Name roles first (surface, raised, text, muted, line, action, action-text, focus, danger, success), then assign values.
- Take the starting color from the product's world: its material, place, packaging, instrument, or artifact. Record where it came from.
- WCAG AA is the floor: 4.5:1 for body text, 3:1 for large text, 3:1 for control boundaries and focus indicators ([S5](../references/sources.md#s5)).
- If an accent cannot carry readable text at AA, use it for areas and choose a darker sibling for text and buttons.

## Review signals

In greyscale the primary action is still identifiable. Every state is specified. `scripts/audit_page.py` reports no contrast failures, and text over images has been checked by eye.
