---
name: design-discovery-orchestrator
description: Research similar products, present approved design directions, and orchestrate efficient UI implementation for new screens, dashboards, pages, routes, or substantial interaction changes; skip pure backend work and trivial visual bug fixes.
metadata:
  short-description: Research, compare, approve, and implement UI directions efficiently
---

# Design Discovery Orchestrator

Use this skill as a design gate and implementation orchestrator. The goal is to
produce original, product-fit interfaces quickly without AI-slop styling,
duplicated research, unapproved visual direction, or unnecessary context use.

## Core contract

- The principal agent owns scope, sequencing, user approval, synthesis, and the
  final acceptance report.
- Use the host's native subagent/delegation capability when available. Subagents
  are read-only during discovery and report to the principal agent.
- Research public examples for patterns, not for pixel copying. Do not copy
  proprietary text, code, branding, assets, exact layouts, or visual identity.
- Preserve the target repository's product shell, design tokens, architecture,
  security boundaries, and existing component conventions.
- Never fabricate data, product capability, performance, or evidence states to
  make a screen appear complete.
- Never perform remote writes, deployment, publication, or destructive cleanup
  unless the user explicitly authorizes that action.

## Activation and first response

Activate for a new screen, page, dashboard, route, navigation surface, modal,
drawer, chart/table experience, responsive redesign, or material interaction
change. Do not run the full workflow for backend-only work, copy-only work, or a
small visual bug whose design direction is already established.

First classify the request:

1. platform/product type: SaaS dashboard, mobile app, marketing site, admin
   console, developer tool, commerce, or another category;
2. target users and primary workflow;
3. requested surface and repository/stack, if known;
4. whether the user supplied a visual reference or explicitly delegated design
   selection;
5. whether the task is visual exploration, functional UI delivery, or both.

Infer these from the request and repository when reliable. Ask only one concise
question if a missing decision materially changes the research. Do not ask the
user to repeat information already available in the prompt or repository.

## Phase 0: Context pack

Read the smallest authoritative context pack once:

- repository agent rules and contribution instructions;
- product brief/PRD and the relevant feature specification;
- existing page/route and nearby components;
- package manifest, design tokens, component registries, and test commands;
- user-provided screenshots, URLs, and constraints.

Record paths rather than pasting full documents into subagent prompts. Preserve
unrelated working-tree changes. For an experimental UI task, propose a separate
branch/worktree and an explicit changed-file allowlist.

## Phase 1: Focused parallel discovery

Use the smallest set of distinct lanes that covers the risk. The default budget
is three discovery agents: product-pattern research, repository/design-system
audit, and UX/accessibility/state review. Add the component/motion lane only for
complex or high-risk work. Never exceed four discovery agents, twelve public
reference pages, or three research rounds for one task without user approval.

| Lane | Question | Output |
| --- | --- | --- |
| Product-pattern researcher | Which public products solve the same user workflow, and what interaction patterns are worth adapting? | 3–5 relevant references with URLs and pattern notes |
| Repository/design-system auditor | What shell, tokens, components, routes, data, and constraints already exist? | reusable files, gaps, and allowed extension points |
| UX/accessibility/state reviewer | Which states, transitions, responsive behaviors, and accessibility requirements matter? | state matrix and acceptance risks |
| Component/motion specialist | Which installed primitives or skills can implement the chosen direction without new dependencies? | verified component/skill mapping and motion budget |

Run independent lanes in parallel. Do not assign overlapping “research the
design” tasks. Each lane returns only findings, evidence paths/URLs, blockers,
recommended actions, and checks performed.

Create one research packet at the repository's approved design-doc location (or
in a temporary workspace for read-only work). It must contain the task id, the
lanes used, source URLs, deduplicated findings, rejected references, open
questions, and a timestamp. Later agents read this packet instead of repeating
the same browsing. If the repository has no approved documentation location,
state that the packet is ephemeral and include its path in the final report.

## Phase 2: Public reference research

Use public sources only. Start with a small relevant set, then stop when the
reference board has enough contrast. Useful sources include:

- [Inspora](https://www.inspora.design/) for broad visual and product
  inspiration;
- [Unsection](https://www.unsection.com/) for section-level information
  architecture and page patterns;
- [Landingfolio](https://www.landingfolio.com/) for curated sections,
  components, templates, and implementation-oriented references;
- public documentation and screenshots from direct competitors or adjacent
  products when the workflow is relevant.

For every candidate record:

- source name and public URL;
- screenshot/preview evidence when available;
- the specific hierarchy, interaction, density, or composition worth adapting;
- fit with the product's users and current shell;
- implementation cost and responsive/accessibility implications;
- what must not be copied;
- license status, or explicitly mark it “pattern-only, no asset reuse.”

If browser/preview tooling is available, inspect the source using that workflow.
If not, use public pages or official documentation and state the limitation.
Never claim a page was inspected when it was not accessible.

## Phase 3: Reference board and approval gate

Present no more than three genuinely different design directions. For each,
include:

- direction name and one-sentence thesis;
- public references and preview links;
- layout, density, type, color, component, and motion characteristics;
- fit with the existing product shell;
- trade-offs, accessibility concerns, and estimated complexity;
- anti-patterns and copying boundaries;
- a recommendation, clearly labeled as a recommendation.

Then stop and ask the user to choose a direction, request a hybrid, or reject
the options. Do not implement before selection.

If the user explicitly delegates the design choice, choose one direction,
explain why, label it “self-authored,” and continue. Do not create an artificial
approval loop after explicit delegation.

## Phase 4: Freeze the design brief

After selection, write or present a compact design brief containing:

- selected direction and references;
- observed facts versus assumptions;
- target users and primary workflow;
- information architecture and layout zones;
- tokens, typography, spacing, and component inventory;
- loading, empty, error, partial, stale, unauthorized, unsupported, and
  insufficient-data states;
- responsive behavior and accessibility requirements;
- motion budget and reduced-motion behavior;
- existing files to reuse, files allowed to change, and explicit non-goals;
- component-audit evidence paths showing which installed/repository primitives
  were reused or why an existing primitive was insufficient;
- acceptance criteria and visual verification plan.

Do not begin functional UI wiring if the required data/API contract is not
available. Use an explicitly labeled fixture-only visual exploration when that
is the approved scope; never make fixtures look like live production evidence.

## Component and skill routing

Before creating a component or adding a dependency, inspect the repository and
installed sources:

- use `beui` and `shadcn` guidance for existing primitives and composition;
- use `frontend-design` and `ui-ux-pro-max` for visual direction, anti-slop
  review, responsive layout, charts, and accessibility;
- use `statechart` for complex multi-state workflows such as loading/filter/
  drawer/approval/recovery flows;
- use `stageshow` for product-demo illustrations, mocked product shots, or
  cursor walkthroughs;
- use `scroll-craft` only for deliberate scroll-led marketing experiences;
- use `animate`, `framer-motion-animator`, or `motion-framer` only when motion
  has a clear user-visible purpose and respects reduced motion.

Do not force marketing motion patterns into operational dashboards. Do not
invent React Bits imports or assume a library is installed; verify the package
or source first. Prefer existing repository primitives over a new component
library. Use semantic tokens and real product content, not generic placeholders.

## Phase 5: Implementation orchestration

Use an isolated branch/worktree when requested or when the change is
experimental. Keep implementation ownership narrow:

1. one implementation agent owns the approved UI slice;
2. one independent visual/accessibility verifier reviews the result;
3. add a functional/test or security reviewer only when the feature risk needs
   it;
4. the principal agent routes findings to the owning lane and prevents scope
   creep.

Completion requires the principal agent to confirm: one frozen direction, one
changed-file allowlist, no unresolved blocking research question, and one
independent verifier assigned. If any condition is missing, remain in planning
and do not start implementation.

Do not let UI agents patch backend contracts, hide failed reads, or invent
telemetry fields. Keep route, data, permission, and audit boundaries intact.

## Verification and repair loop

Verify in this order:

1. changed-file allowlist and scope audit;
2. focused component/API/state tests;
3. typecheck and scoped lint;
4. browser or screenshot verification at supported desktop/mobile sizes;
5. keyboard, focus, semantic roles, contrast, reduced-motion, and responsive
   checks;
6. production build and relevant integration checks.

Classify each failure as contract, data, authorization, state, visual,
accessibility, performance, or verification. Route it to one owner, rerun the
focused gate, then rerun the affected package gate. Reopen only gates affected
by the fix. Stop when acceptance criteria pass or when a user decision or
missing authority is a clear blocker.

## Token-efficiency policy

- Read canonical documents once and pass paths, not copied documents.
- Use one context pack and one research packet per task.
- Run independent discovery in parallel; serialize implementation and dependent
  verification.
- Use the smallest agent set that covers the risk; one implementer and one
  verifier is the default for small work.
- Limit the user-facing board to three directions.
- Preserve rejected references and verified findings as artifacts; do not repeat
  the same browsing or repository audit.
- Return concise reports with findings, evidence, blockers, actions, and checks.
- Include gate status, command/output evidence paths, screenshot paths, and an
  explicit `N/A` reason for checks that cannot run.
- Run focused checks after each slice and full checks only at defined gates.
- Avoid progress narration, duplicate summaries, speculative features, and
  unnecessary file reads.

## Final handoff

Report:

- selected direction and how it was adapted rather than copied;
- files changed and files intentionally untouched;
- subagents used and duplicate work avoided;
- components and skills used;
- checks run and their results;
- known limitations, deferred work, and unsupported states;
- uncommitted, unpushed, deployment, or publication status.

