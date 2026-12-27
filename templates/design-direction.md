# Template: Design Direction

**Prevents:** starting to style before anything has been decided, and losing the direction halfway through the build.

**Use when** designing or redesigning a page. **Skip when** making a small change inside an existing direction.

**Required fields:** all except those marked optional. Delete optional fields rather than filling them with general statements. One page is normal; length is not rigor. In a project repository, save it as `DESIGN.md` so later work follows it.

**Enters review** at the pre-code gate, then again as the standard for the rendered page.

```markdown
# Direction: <product>

## Truth
Product in one sentence a customer would use:
Primary audience and the moment they arrive:
Primary action, and what happens after it:
Top three doubts:
Must stay true / must not claim:

## Evidence
| Belief | Level (evidence, observed, practice, inference, hypothesis) | What would change our mind |

## Idea
Things from the product's world:
Organising idea, and why it belongs to this product:
Should feel:            Must not feel:
Will not use (category clichés and unchosen defaults):

## System
Type: faces, roles, scale, and the reason
Color: role → value, and where the starting color comes from
Space and composition: grid, density, rhythm, the one departure
Imagery: what is shown, source, rights
Interaction and states:
Motion: what moves and why, or "none" and why

## Page
| # | Visitor's question | Section's answer | Form | Proof |

## Limits
Accessibility: target level, known risks, how checked
Performance: budget for LCP, INP, CLS, page weight, third parties

## Open
Missing content, unsourced claims, assumptions to verify:
```
