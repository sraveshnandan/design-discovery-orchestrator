# Contributing

Keep contributions focused on repeatable design-discovery and UI-orchestration
workflows.

Before opening a pull request:

1. Run `python3 plugins/design-discovery-orchestrator/scripts/validate_package.py`.
2. Run the Codex skill validator against the skill directory.
3. Forward-test changed behavior with a realistic UI request.
4. State what changed, what was verified, and what was intentionally not tested.
5. Do not copy proprietary code, assets, text, or visual identity from reference
   products.

Avoid adding generic advice, duplicate research, framework-specific imports, or
new dependencies without a concrete need. Changes to the workflow should remain
token-efficient and preserve the user-selection gate.
