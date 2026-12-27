# Checklist: Rendered Page

**Protects:** the gap between an approved direction and what people actually see.  
**Runs:** after each complete build and after material changes.  
**Evidence:** audit output and screenshots, not the source code.  
**Ownership:** the builder first; an independent reviewer for important launches. Revise when a defect reaches users.

## 1. Measure

```bash
python3 scripts/audit_page.py path/to/index.html --out audit
```

Fix every error. Give each warning a fix or a reason. Answer "who chose this, and why?" for each signal. Budgets and criteria come from [S5 and S7](../references/sources.md).

If no browser is available, say that the page was not rendered. Do not describe it as verified.

## 2. Look

Open the screenshots at each width and check:

- Does the eye land where the ranked message says it should?
- Is any text clipped, overlapping, orphaned, or over a busy image?
- Do neighbouring sections look deliberately related or merely repeated?
- Is there one thing worth remembering, and does it belong to this product?
- What looks weakest? Fix that before adding anything.

## 3. Use

- Complete the main action with only a keyboard, including one deliberate error.
- Zoom to 200% and then 400%.
- Turn on reduced motion; turn JavaScript off.
- Try the longest real content and the longest supported language.
- Follow every link. No `#`, no dead button.

## 4. Compare

Set the result beside the direction. Where they differ, one of them is wrong; correct it.

**Outcomes.** `Pass`: no errors, warnings explained, main action completed. `Refine`: cosmetic differences remain and are listed. `Reconsider`: the direction itself does not work when seen. `Blocked`: false claim, main action broken, or content unreachable by keyboard.

**Severity.** Errors in the main path are critical anywhere on the page.
