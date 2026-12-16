# Finish the change and protect the work

## Prevent branch sprawl

- Keep one releasable mainline per repo. Before work begins, check for an open PR, related branch/worktree, or an existing owner of the same outcome. Extend the canonical effort instead of creating another version. Where independent slices can move safely, give each owner an exact scope, target revision and verification point. Reconcile the results with one root owner.
- Start from the verified current target when practical. Isolate work in an existing clean worktree or a new one without displacing another user's checkout. Open a draft PR early when its publication is authorized, carry evidence there, and land reviewable slices frequently. If a feature needs longer, use an existing reversible toggle or coherent seam where useful rather than a long-lived fork. Use queue or batch protections only where concurrency warrants them and the repo already allows them.
- Tag released commits when one supported deployed version suffices; keep release branches only for actual parallel support or bounded stabilization, with an owner and exit condition. Land normal fixes on main, then backport narrowly when that fits policy. DORA's integration cadence and active branch counts are diagnostic signals, not deletion quotas.
- A paused local effort still needs a discoverable handoff: branch, full commit, intended destination, remaining blocker, and where any tests ran. If it has no responsible destination, label it honestly instead of calling it shipped.

## Release gates are separate

1. Recheck the exact base/head, diff, outstanding work, and required policies. Verify tests against the revision being proposed. Separate a baseline failure from a regression; don't bypass required gates or hide an unresolved failure.
2. If authorized, publish the branch and verify its remote head or PR. For merge, verify the authorized diff reached the intended target and not just a closed PR. For deployment, use the existing pipeline and verify the actual environment/build and a read-only smoke, not merely a queued job. If waiting, retain a durable follow-up tied to the same change where available.
3. If a branch may be retired, use AxolDad Prune. Prove integration or explicitly authorized retirement, check worktrees/dependencies/protection/current tip, and verify a recoverable archive where needed. For squash/rebase or later pushes, identify residual work. No blanket delete, no force-push, no automatic prune on install or review. If a requested test relies on separate unmerged product behavior, report that dependency rather than shipping it under a test-only approval.

When a release is test-only and the repo has no deployed service, report that plainly. When a UI patch requires backend support, verify the pairing rather than declaring the frontend sufficient. Where approval stops at review, finish the review and name the exact next action without taking it.
