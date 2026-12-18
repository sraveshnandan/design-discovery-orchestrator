# Design Discovery Orchestrator

A Codex/ChatGPT skills-only plugin for turning UI requests into an efficient,
evidence-based design and implementation workflow.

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

## Install as a custom marketplace

```bash
codex plugin marketplace add sraveshnandan/design-discovery-orchestrator
```

Then install `design-discovery-orchestrator` from the marketplace, or invoke
the included skill explicitly as `$design-discovery-orchestrator`.

Validate a checkout before publishing changes:

```bash
python3 plugins/design-discovery-orchestrator/scripts/validate_package.py
```

## Direct skill installation

```text
$skill-installer install https://github.com/sraveshnandan/design-discovery-orchestrator/tree/main/plugins/design-discovery-orchestrator/skills/design-discovery-orchestrator
```

## Scope

This plugin contains instructions only. It does not access credentials, modify
production systems, install arbitrary packages, or copy proprietary design
assets. Public marketplace publication remains subject to the plugin directory
submission and review process.

