# Pattern: The Action and Its Form

## Problem

The visitor is willing. The page must now ask for as little as possible, honestly, and handle what goes wrong.

## Context

Depends on what the business truly needs at this moment, how sensitive the data is, and the device.

## Forces

Lead quality against completion. Speed against reassurance. One path against several ways to make contact.

## Options

| Action | Fits when | Costs |
| --- | --- | --- |
| Direct purchase or sign-up | Clear offer, low risk | Few second chances |
| Try without an account | Value shows quickly | Engineering, abuse handling |
| Short form, details later | Follow-up by a person | Less qualified leads |
| Longer qualifying form | Expensive sales time | Fewer completions |
| Phone, message, or booking | Local, urgent, or complex | Someone must answer |

## Decision heuristics

- For every field ask who uses it and when. If nobody uses it before the next contact, remove it.
- Label the button with the result and state the next step beneath it: what happens, when, and whether it costs anything.
- Use visible labels above fields. Placeholder text is an example, never the label.
- Set `type`, `autocomplete`, and `inputmode` correctly so phones and password managers help.
- Validate when the person leaves a field or submits, not while they type. Say how to fix it, keep what they entered, and move focus to the first error.
- Design all states: resting, focus, sending, error, network failure, success. Success should say what happens now.

## Trade-offs

Fewer fields raise completions and can lower lead quality. A sticky mobile action keeps the step available and takes space from reading.

## Contraindications

No pre-ticked consent, hidden costs, forced account creation for a simple request, or CAPTCHA puzzles as the first defence.

## Failure modes

A form that posts nowhere. "Submit". A success message that disappears. An error shown only in red.

## Accessibility and performance impact

Targets are at least 24×24 CSS pixels (WCAG 2.2 AA); about 44 is more comfortable on touch. Focus must not be hidden behind a sticky bar, and information already given must not be asked for again in the same process ([S5](../references/sources.md#s5)). Errors are linked to their field and announced. Load booking or payment widgets on demand.

## Review signals

- **Pass:** completed with a keyboard and on a phone, including one deliberate error.
- **Refine:** works, but wording leaves the next step unclear.
- **Reconsider:** a field has no owner.
- **Blocked:** no working destination, or data use is not disclosed.

Principles: [trust](../knowledge/trust-and-persuasion.md), [message](../knowledge/message-and-copy.md).
