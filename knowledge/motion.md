# Motion

**Read when** deciding whether anything should move, and how.

## Why this principle exists

Movement takes attention whether or not it deserves it. Used well it shows cause and effect, continuity, or how the product behaves. Otherwise it delays reading.

## When to use it

- Feedback on an action.
- Continuity when something changes place or state.
- Demonstrating a process that a still image cannot show.
- One composed moment that expresses the product's character.

## When not to use it

When it hides content until scroll, repeats on every section, or runs beside text that must be read. Stillness is a valid motion strategy; record it as a decision.

## Trade-offs

Motion can explain quickly and make a page memorable. It costs engineering time, battery, main-thread work, and testing for people who are made ill by it.

## Psychological effect

- **Established evidence:** sudden movement in the periphery captures attention.
- **Expert practice:** interface responses feel direct at roughly 100–200 ms; larger transitions at 200–500 ms. Past that, people wait.

## Common beginner mistakes

- Fade-and-rise on every element, with content at `opacity: 0` if the script fails.
- Counting-up numbers, cursor followers, and marquees with no message.
- Hijacked scrolling.
- Treating reduced motion as "turn it all off" and losing information the animation carried.

## Expert observations

- Enter with ease-out, leave with ease-in and faster. Linear suits only continuous processes and scroll-linked effects.
- The animation should be interruptible: a second click mid-transition must not queue.
- If it is only good the first time, it should play only the first time.

## Decision heuristics

- Finish the sentence "This moves because…". If the ending is "it looks nice", stop at one instance or none.
- Animate `transform` and `opacity`; avoid properties that trigger layout.
- Prefer CSS. Scroll-driven animations can remove a scroll script, but put them inside `@supports (animation-timeline: view())` with a complete static page as the base ([S7](../references/sources.md#s7)).
- Write the static state first and add motion under `@media (prefers-reduced-motion: no-preference)`.
- Anything that moves by itself for more than five seconds beside other content needs a way to pause it ([S5](../references/sources.md#s5)).

## Review signals

With JavaScript off and with reduced motion on, all content is present. A screen recording with no sound still explains why each movement exists.
