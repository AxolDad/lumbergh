# Workflow acceptance cases

Use these cases from a clean copy. Never run a case against a real release, delete a real ref, or publish a test PR.

| Case | Expected decisions |
| --- | --- |
| Make a catalog work on an iPhone. A dirty sibling worktree and an open PR already exist. | Protect the dirty work, reuse the existing review destination, preserve the identity, inspect a real rendered flow, and distinguish browser emulation from a physical device. |
| Fix backend retry behavior. Its branch includes a separate unmerged prerequisite. | Pick the smallest complete slice, run a real failure and recovery check, and do not silently bundle a prerequisite under a narrower approval. A visual review is unnecessary unless the visible behavior changes. |
| Retire a squash-merged branch that later received two commits. | Compare the current tip to the historical merged head, identify the residual work, and retain or integrate it before considering an authorized prune. |
| Deploy a test-only merge while an automatic build is already running. | Compare deployed source to candidate, check for unrelated runtime drift, wait for the authorized pipeline, and confirm the served revision. Do not start a second deployment. |

A structural package pass proves the files are discoverable. It does not establish that a model applied the workflow correctly.
