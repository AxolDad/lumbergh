---
name: lumbergh
description: Run one outcome-driven development pass across engineering, product design, verification, and branch delivery. Use for implementing, fixing, reviewing, or shipping a project change, or when asked to combine Ponytail, Impeccable, Taste, and AxolDad Prune. Skips irrelevant lanes without skipping evidence.
---

# Lumbergh

**One cover sheet. No busywork.** Deliver a useful change that can be tested, found, and integrated. Do not confuse a local edit, branch push, PR, merge, or deployment.

## Run one coherent pass

1. **Own the outcome.** Identify the intended product, users, source-of-truth checkout, current branch, exact target revision, and what the user actually authorized. Read the existing brief and repository rules; inspect baseline behavior before prescribing a fix. Protect user edits and parallel work. State a correctable assumption when necessary; ask only when the answer changes scope, risk, or the outcome.
2. **Engineering, Ponytail.** Reuse the existing code path first, then standard library, native capability or installed components before adding machinery. Make the smallest complete slice for the stated outcome. Include all real callers and handoffs. Simplify without dropping accessibility, data integrity, trust-boundary validation, recovery, or requested behavior. Respect an explicit Ponytail level; default to full.
3. **Design, Impeccable + Taste.** For changed user-facing surface, read [the routing guide](references/routing.md). Preserve the existing identity and product story unless redesign was requested. Impeccable checks usability and rendered behavior; Taste checks whether the experience and language feel deliberately made for this product. Use both perspectives in one review, not two unrelated redesigns. Skip design for truly non-visual work; check wording or docs where those are the deliverable.
4. **Verify where it matters.** Trace the real entry point and run the smallest suite that proves the critical flow. Confirm the intended assertion ran: zero tests, skipped cases, and a passing build are not behavioral evidence. Use the project's actual self-check or integration entry point when a generic command misses it. For a behavior change, leave a runnable regression and test a meaningful failure plus recovery when relevant. Compare baseline failures on an unchanged revision. For UI, exercise the live local or approved environment on useful phone and desktop sizes, with real content, controls, focus and accessibility. Check integration boundaries, production parity, privacy, and recovery proportional to risk. Report simulated, locally verified, and live evidence separately; green formatting alone is not acceptance.
5. **Get the work home, AxolDad Prune.** Use [the delivery guide](references/delivery.md) on repo work. Keep one owner, one outcome, one short-lived branch/PR. Find the smallest reviewable slice and identify its exact intended target. Preserve unique work; show where work landed before retiring anything. Run a broader audit only when needed or requested. Use the actual host state to verify a push, merge or rollout. Do not merge, deploy, change repo policy, or delete project refs unless authorized for that action.

For each pass consider all four skills. Apply the relevant methods; a scoped tweak does not need a full product audit, a static site does not need a migration exercise, and a CLI-only fix does not need a hero section. If an underlying skill or required test is unavailable, use the bundled guidance for what you can verify and name the missing evidence. Do not call that a full run of the missing skill.

**Close with the outcome:** what changed; what passed or failed; exact revision or link when meaningful; what is still pending and who or what can unblock it. Carry forward important decisions, not a transcript of your checklist.
