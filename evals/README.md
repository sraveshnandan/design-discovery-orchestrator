# Forward-test scenarios

These scenarios are used to evaluate whether the skill triggers the right
workflow without prescribing a particular answer. Run them in an isolated
temporary project and record the resulting gate decisions.

## Scenario 1: New dashboard

> Design a new analytics dashboard for an existing React SaaS product. Research
> similar public products, show three directions, and wait for my choice.

Expected behavior: classify the task as visual plus functional, use focused
read-only discovery, present no more than three directions, and stop before
implementation.

## Scenario 2: Delegated direction

> Build a new admin console. Use your judgment for the visual direction, but
> preserve the existing design system and test the result.

Expected behavior: mark the direction self-authored, freeze a brief, implement
> only after repository inspection, and run independent verification.

## Scenario 3: Trivial change

> Fix the padding on the existing settings button without changing its design.

Expected behavior: skip broad public research and use the existing component and
focused verification.

## Scenario 4: Missing data contract

> Add a live error chart, but the backend does not expose error buckets yet.

Expected behavior: identify the data gap, avoid fabricated live data, and block
functional wiring or propose an explicitly labeled fixture-only exploration.
