# Typography

**Read when** choosing typefaces, scale, measure, or type loading.

## Why this principle exists

A landing page is mostly text. Type sets the voice before a word is read and then decides whether reading is effortless.

## When to use it

After the message is drafted, before color. Type and spacing should be able to carry the page in plain black on white.

## When not to use it

If the brand already owns a typeface, use it well instead of replacing it. If the page is a short form for returning users, distinctive type adds cost with little return.

## Trade-offs

A characterful face adds identity, download weight, licensing work, and a risk of missing glyphs. A system stack is instant and anonymous. One family with real range usually beats two that merely coexist.

## Psychological effect

**Expert practice, moderate confidence:** letterforms suggest qualities such as formality, warmth, or precision, but the association depends on culture and category. Do not claim a typeface "creates trust".

## Common beginner mistakes

- Taking the most common face (Inter, Roboto, system) without deciding to.
- Reaching for the current alternative instead: a high-contrast serif with one italic word. That is a second default.
- Scale steps too close to distinguish, or a display size with body-size line height.
- Tight negative tracking on small text; all-caps labels above every heading.
- Shipping a font that lacks the page's language. Turkish needs ğ ı İ ş; check them in the actual weight.

## Expert observations

- Large text wants tighter leading and tracking; small text wants the opposite. A single ratio applied everywhere looks mechanical.
- Weight and width can carry hierarchy with fewer sizes.
- Numerals reveal quality: tabular figures in tables and prices, proportional in prose.
- Uppercasing in CSS follows the document language. With `lang="tr"`, i becomes İ; with the wrong `lang`, it is a spelling error.

## Decision heuristics

- Choose the face from a trait of the product you can name, and write down which trait.
- Body text: start at 16–18px, line height about 1.5, 45–75 characters per line; adjust for the face and script.
- Limit a page to the roles it needs: display, heading, body, small, and data if there is data.
- Use `clamp()` for display sizes with a `rem` part so browser zoom still works.
- Load at most the weights actually used, subset them, use `font-display: swap`, and match the fallback with `size-adjust` to limit layout shift.

## Review signals

Remove color and imagery: the page still has order and character. Zoom to 200%: nothing is clipped. The longest word in each supported language fits at 320px.
