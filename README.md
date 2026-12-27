# Master Landing Designer

Master Landing Designer is a constitutional Design Intelligence system for coding agents that support Agent Skills, including Claude and Codex. It helps an agent understand a product, reason about its audience, make coherent landing-page decisions, record why, build the page, and then render and audit the result.

It is not a prompt collection, component library, template gallery, or shortcut to a fashionable aesthetic. It is an operating system for design judgment.

## Vision

Enable agents to create landing pages whose quality comes from disciplined reasoning rather than visual imitation.

Premium landing pages work because their decisions reinforce one another: the promise is clear, attention follows meaning, typography carries voice, spacing reveals relationships, color communicates roles, motion has purpose, interaction earns trust, and accessibility and performance remain part of the design. This repository exists to make that reasoning explicit, reusable, and reviewable.

## Mission

Build a living knowledge system that teaches why design principles exist, when they apply, when they fail, what they cost, how they affect people, and how experts decide among valid alternatives.

The system converts product and audience evidence into:

1. product-specific design direction;
2. documented material decisions;
3. a coherent visual and behavioral system;
4. structured accessibility and performance strategies;
5. repository-wide design review; and
6. implementation constraints that code can trace back to approved reasoning.

## Goals

- Put reasoning before implementation.
- Develop durable Design Intelligence rather than collect recipes.
- Make evidence strength, assumptions, trade-offs, and risks visible.
- Produce original directions grounded in product truth and audience needs.
- Treat typography, spacing, color, hierarchy, composition, interaction, and motion as one system.
- Treat accessibility as mandatory and performance as a feature.
- Record important choices in a consistent Decision Record format.
- Review every direction across visual, human, technical, brand, and conversion dimensions.
- Turn recurring review findings into better future decisions.
- Preserve a foundation that future knowledge can extend without contradiction or context bloat.

## Repository Architecture

The repository follows an authority hierarchy and a progressive-disclosure model.

```text
master-landing-designer/
├── CONSTITUTION.md       # Highest authority and immutable principles
├── SKILL.md              # Create, review, and focused-change workflows
├── AGENTS.md             # Repository-wide agent behavior
├── README.md             # Human entry point
├── CONTRIBUTING.md       # Evidence and review requirements
├── CHANGELOG.md          # Version history
├── LICENSE               # MIT license
├── knowledge/            # Durable principles and conceptual models
├── patterns/             # Contextual decision patterns
├── examples/             # Annotated reasoning traces
├── prompts/              # Limited diagnostic inquiry protocols
├── templates/            # Structures for reasoning artifacts
├── checklists/           # Post-reasoning verification instruments
├── assets/               # Governed source materials for future outputs
├── references/           # Standards, research, citations, and provenance
├── scripts/              # Rendered-page audit and repository checks
├── evals/                # Scenarios and fixtures for testing the skill
└── docs/superpowers/     # Approved architecture and implementation records
```

### Authority hierarchy

1. [Repository Constitution](CONSTITUTION.md)
2. [Skill protocol](SKILL.md) and [global agent instructions](AGENTS.md)
3. repository governance documents
4. collection indexes
5. individual knowledge artifacts

Higher authority wins when guidance conflicts. Constitutional compliance is a blocking gate.

### Design Intelligence loop

The system follows a closed reasoning loop:

```text
Product and audience evidence
        ↓
Relevant principles and contextual patterns
        ↓
Options, decisions, rationale, trade-offs, and risks
        ↓
System synthesis
        ↓
Design Review Framework + constitutional review
        ↓
Approved implementation constraints
        ↓
Review findings improve future decisions
```

### Knowledge Document Contract

Every knowledge document explains:

- why the principle exists;
- when to use it;
- when not to use it;
- trade-offs;
- psychological effect;
- common beginner mistakes;
- expert observations; and
- decision heuristics.

This contract prevents the repository from becoming a warehouse of unexplained advice.

### Decision Records

Material choices use one structure:

1. Context
2. Problem
3. Options Considered
4. Decision
5. Rationale
6. Trade-offs
7. Risks
8. Review Checklist

Decision Records preserve judgment. They allow a reviewer to challenge the reasoning, trace implementation back to intent, and revise knowledge when evidence changes.

### Design Review Framework

Every landing page is reviewed through:

- visual hierarchy;
- typography;
- spacing;
- color;
- contrast;
- composition;
- motion;
- accessibility;
- performance;
- conversion;
- originality; and
- brand consistency.

Findings are classified as `Pass`, `Refine`, `Reconsider`, or `Blocked` and must identify the underlying decision to revisit.

## Roadmap

### v0.1 — Constitutional foundation

- Establish the Repository Constitution.
- Define Design Intelligence, Decision Records, and the Design Review Framework.
- Create the complete pre-code skill workflow.
- Establish collection contracts and open-source governance.

### v0.2 — Working knowledge and rendered review

- Fill the collections with principles, patterns, templates, checklists, and sources.
- Add review and focused-change paths.
- Verify pages in a browser, not only on paper.

### Next

- Run the scenarios in `evals/` across models and record what fails.
- Add examples for contexts the repair-shop example does not cover, such as software and high-consideration services.
- Extend knowledge only where repeated review findings show a gap.

## Rendered-Page Audit

`scripts/audit_page.py` opens a page in a real browser at three widths and reports errors, warnings, common unchosen defaults, and claims that need a source. It checks contrast, reflow, keyboard focus, targets, labels, reduced motion, content without JavaScript, and loading behavior, and saves screenshots.

```bash
pip install playwright && playwright install chromium
python3 scripts/audit_page.py path/to/index.html --out audit
```

It supports judgment and does not replace it. Automated checks find only part of accessibility problems, and one laboratory run is not field performance data. Phrase checks for button labels and stock wording cover English only.

## Installation

### Claude Code

```bash
git clone https://github.com/wjeasz4/master-landing-designer.git ~/.claude/skills/master-landing-designer
```

### Claude app

Download the repository as a ZIP and upload it as a skill, where your plan and organization allow custom skills.

### Codex on macOS or Linux

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/wjeasz4/master-landing-designer.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/master-landing-designer"
```

### Codex on Windows PowerShell

```powershell
$skillsRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $env:USERPROFILE '.codex\skills' }
New-Item -ItemType Directory -Path $skillsRoot -Force | Out-Null
git clone https://github.com/wjeasz4/master-landing-designer.git (Join-Path $skillsRoot 'master-landing-designer')
```

Restart or reload the agent if the environment does not discover newly installed skills immediately.

To update an existing Codex installation (use the matching path for Claude Code):

```bash
git -C "${CODEX_HOME:-$HOME/.codex}/skills/master-landing-designer" pull --ff-only
```

## Usage

Invoke the skill when designing, redesigning, planning, critiquing, or implementing a landing page.

Provide the strongest available product context:

- what the product is and the value it can credibly claim;
- who the page is for and what situation brings them there;
- the desired conversion outcome;
- brand attributes and existing constraints;
- content, research, analytics, or user evidence;
- technical, accessibility, legal, or performance constraints; and
- what is already decided versus still open.

An illustrative request can be concise:

```text
Use master-landing-designer to create a landing page for <product>. Here is what we know: ...
```

```text
Use master-landing-designer to review https://example.com. What should we fix first?
```

The agent chooses one of three paths:

- **Create:** understand, direct, decide, pass the pre-code gate, build, render and review, hand over.
- **Review:** audit the page and report the three most important fixes, then the evidence.
- **Change:** make one change inside the existing system.

The gates always apply; the amount of documentation scales with the size of the task.

The output should explain why the direction fits the product. If it could be transferred unchanged to an unrelated product, it is not specific enough.

## Design Philosophy

Reasoning outlives recipes. Principles outlive trends.

The repository is inspired by the discipline of products such as Apple, Stripe, Linear, Vercel, Raycast, Framer, and Notion, but it does not reproduce them. It extracts transferable principles:

- focus and disciplined reduction;
- clarity for complex products;
- purposeful density and operational speed;
- coherent systems and precise hierarchy;
- efficiency and immediate feedback;
- expressive composition and intentional motion; and
- flexible structure with calm usability.

These principles are inputs to judgment, not a combined visual style. Brand resemblance is not evidence of quality.

Premium does not mean more animation, larger type, darker surfaces, softer gradients, or extra decoration. It means the experience makes deliberate promises and keeps them: perceptually, emotionally, technically, and ethically.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. Contributions must comply with the [Repository Constitution](CONSTITUTION.md), satisfy the owning collection's contract, distinguish evidence from inference, and improve reusable Design Intelligence.

The repository values focused corrections and well-supported disagreement. Review the rationale, not just the output.

## License

Master Landing Designer is available under the [MIT License](LICENSE).
