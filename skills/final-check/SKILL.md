---
name: final-check
description: Use when the user requests a final review and cleanup after implementation, asks to check all new code for defects, unused or redundant code and security vulnerabilities, or wants tests and documentation checked before handoff. Does not trigger merely because code was edited.
---

# Final check

Review the complete change, fix confirmed problems, and verify the resulting code. Adapt to the repository's language, tooling, and rules. This is a review-and-fix workflow; honor an explicit review-only request by reporting findings without editing.

## Establish scope

Read applicable repository instructions and the feature requirements from the conversation, issue, or specification. Discover documented test and build commands. Follow local architecture, compatibility, accessibility, and documentation requirements.

Inspect the working tree before editing. Account for committed feature changes, staged and unstaged changes, and relevant untracked files. Preserve unrelated user work. Keep the index unchanged unless the user requests staging; apply fixes to the working tree while preserving unrelated hunks, including in partially staged files. Do not reset, stash, or discard changes to simplify the review.

Use the user's named comparison base first. Otherwise infer the feature's base from session history, branch history, or PR metadata, and state it. Review the complete feature diff, not only the latest commit or unstaged changes. If the base is ambiguous, review the known changes while asking for the missing scope. Without version control, use the supplied change list or session history and disclose the limit.

Keep a compact coverage checklist of changed files or subsystems. Every changed item must be reviewed or explicitly marked unreviewed with a reason. Inspect generated output through its source, generation process, and relevant checks. Read surrounding code, callers, and consumers where needed to understand behavior.

## Review and repair

### Correctness and maintainability

Compare behavior with the requirements. Trace normal, boundary, failure, and recovery paths. Check contracts between components, validation, state transitions, async ordering, resource cleanup, error handling, and compatibility where relevant. For UI changes, check accessibility and responsive interaction using the project's verification workflow.

Look specifically for unused imports, variables, files, exports, dependencies, unreachable branches, duplicate logic, obsolete fallbacks, debug leftovers, misleading comments, and unnecessary abstractions. Simplify when the evidence supports it. Keep useful boundaries and avoid broad rewrites or stylistic churn.

Before deleting anything, check runtime discovery, reflection, registries, templates, configuration, build scripts, public APIs, and external consumers as applicable. A text search with zero matches is a lead, not proof of dead code. Edit maintained sources and regenerate derived files using the project workflow.

For each actionable finding, establish a concrete failure, impact, or maintenance cost. Make the smallest coherent fix that addresses its cause. An acceptable review can produce no changes; do not manufacture findings or abstractions to demonstrate effort.

### Security

Review the changed code and its trust boundaries in depth. Also perform a repository-wide security pass over applicable entry points, authentication and authorization, data access, secret handling, dependencies, CI, and deployment configuration. Prioritize exposed and privileged paths; identify any areas not inspected. Existing security defects are in scope even when they are outside the feature diff.

Trace untrusted input to sensitive operations. Depending on the stack, inspect injection, XSS, CSRF, SSRF, path traversal, unsafe file handling or deserialization, object and tenant authorization, session and token handling, webhook authenticity, sensitive logs, excessive permissions, and resource exhaustion. Test whether controls apply at the actual enforcement boundary.

Use available project scanners and dependency audits to support code review. Confirm advisory details against current authoritative sources and installed versions. Distinguish a scanner alert, a confirmed vulnerable dependency, and a demonstrated application exploit path. Lack of a demonstrated exploit is not proof of safety.

Fix confirmed issues with focused, compatible changes. Evaluate dependency upgrades and regenerate lockfiles through the package manager. Avoid forced bulk upgrades merely to clear an audit report. If a fix requires a breaking migration or unavailable operational decisions, finish the safe local work and report the remaining decision precisely.

Keep secrets out of tool output, reports, and committed fixtures. Use redacted findings and synthetic test values. A removed credential may still need revocation; report that separately. This skill does not authorize live exploitation, credential rotation, production changes, publishing, or source uploads to outside scanners.

## Tests and documentation

For a behavior or security fix, add or update meaningful regression coverage. When feasible, reproduce the failure before applying the fix and confirm the test passes afterward. Cover both rejected inputs and legitimate use so a security fix cannot pass by disabling the feature.

Test observable contracts rather than mirroring implementation details. Preserve valid assertions; investigate failures rather than weakening tests to obtain a green result. Proven dead-code removal or wording-only changes can use existing checks when they cover the affected contract.

Update documentation when behavior, APIs, configuration, setup, operations, or constraints changed. Update examples and environment templates where applicable. Document actual behavior and unresolved setup requirements. Leave accurate documentation alone.

## Verify the final state

Run the repository's required checks and targeted regressions after the last relevant edit. Use applicable lint, type, build, test, security, and browser checks; do not assume a package manager or invent scripts. For required unavailable checks, record the blocker and complete the checks that can run.

Read failures and separate pre-existing problems from review regressions using evidence. Earlier successful runs do not validate later edits. Once checks pass, repeat them only when subsequent changes or unresolved evidence require it.

Inspect the final diff, including new files. Run `git diff --check` and `git diff --cached --check` when using Git, and check new untracked text files for whitespace errors too. Confirm each finding is fixed and verified, disproven, or explicitly unresolved. Stop when coverage is accounted for and required verification is complete or its blockers are reported.

## Report

Give a concise handoff containing:

- The reviewed scope and comparison base.
- Fixes and removals, with useful file references.
- Remaining findings ordered by severity, their impact, evidence, and next action.
- Checks actually run and their results, plus skipped checks and coverage limits.

If nothing actionable was found, say so. Report security conclusions as findings within the inspected scope, never as a guarantee that the project has no vulnerabilities.

Example invocation: `$final-check Review everything added since the branch diverged from main, including my uncommitted changes.`
