# Design Discovery Orchestrator

An agent skill that turns a vague UI request into an approved, evidence-based
design direction and a verified implementation plan—without duplicated
research, unapproved visual decisions, or unnecessary context usage.

For developers building a new dashboard, app, SaaS product, admin console, or
marketing surface.

It makes the agent:

- classify the product and requested surface;
- read a small context pack instead of repeatedly loading the repository;
- delegate focused, non-overlapping research lanes;
- inspect public design references and existing component libraries;
- present up to three design directions before implementation;
- wait for the user's selection unless design authority was explicitly delegated;
- reuse existing components and preserve product-specific constraints;
- verify visual, accessibility, responsive, functional, and scope requirements;
- report duplicate work avoided, checks run, limitations, and repository state.

## Why this exists

Agents often jump from “make this look better” straight to code. This skill
introduces a small human approval gate: research first, compare a maximum of
three directions, freeze the selected brief, then implement with focused
subagents and independent verification.

The default execution budget is three discovery agents, a maximum of four when
the task is complex, twelve public reference pages, and three research rounds.
The skill is deliberately conservative about copying and deliberately strict
about unavailable data, permissions, and accessibility states.

## Quick start

### Skills CLI / skills.sh

```bash
npx skills add sraveshnandan/design-discovery-orchestrator \
  --skill design-discovery-orchestrator
```

Install for a specific supported agent with the CLI's `-a` option, or omit it
to choose interactively.

### Codex plugin

```bash
codex plugin marketplace add sraveshnandan/design-discovery-orchestrator
codex plugin add design-discovery-orchestrator@sraveshnandan-design-skills
```

### Direct skill installation

```text
$skill-installer install https://github.com/sraveshnandan/design-discovery-orchestrator/tree/main/plugins/design-discovery-orchestrator/skills/design-discovery-orchestrator
```

## Example prompts

```text
Design a new analytics dashboard for our existing React product.
Research similar public products, show me three directions, and wait for my
choice before implementation.
```

```text
Redesign this mobile onboarding flow. Preserve the current brand and use the
existing components. First inspect the repository and present a compact
reference board with accessibility and responsive trade-offs.
```

```text
Build an incident investigation screen from the attached screenshot. Use the
same information hierarchy, but create an original XecureCode visual language.
Do not invent data or copy the competitor's assets.
```

## Workflow

```text
Classify request → read context pack → parallel focused research
      → reference board → user selects direction
      → freeze design brief → isolated implementation
      → independent visual/accessibility verification → concise handoff
```

The user-selection step is mandatory unless the user explicitly delegates the
design decision. Non-visual, copy-only, and trivial visual bug fixes skip the
full discovery workflow.

## Supported environments

The skill follows the open `SKILL.md` format and is distributed as a portable
skills-only plugin. It can also be installed through skills.sh into compatible
agents such as Codex, Claude Code, Cursor, Cline, Copilot, and other hosts
supported by the Skills CLI. Availability of subagents, browser tools, and
component libraries depends on the host environment.

Validate a checkout before publishing changes:

```bash
python3 plugins/design-discovery-orchestrator/scripts/validate_package.py
```

## Scope

This plugin contains instructions only. It does not access credentials, modify
production systems, install arbitrary packages, or copy proprietary design
assets. Public marketplace publication remains subject to the plugin directory
submission and review process.

## Quality and maintenance

Every change should pass the package validator and skill validator. Discovery
behavior should be forward-tested with a realistic prompt before release. Keep
the `SKILL.md` focused, move large conditional guidance into references, and
record behavior changes in [CHANGELOG.md](CHANGELOG.md).

If this workflow saves you time, a GitHub star, issue with a concrete use case,
or small documentation improvement is more useful than artificial promotion.

