# Epilepsy12 roadmap

Keep the service stable through the cohort 8 submission deadline on **12 January 2027 inclusive**. Defer major changes until the audit team confirms submission has finished. Prioritise submission blockers and urgent safety or security fixes. Use the intervening time for reproduction, tests, documentation and triage.

Legend: [x] done, [~] in progress, [ ] not started

## Quick notes and next actions

Add one line per action with the next unused `R` number and a GitHub link where available. Keep identifiers when moving items. Never renumber or reuse them.

- [ ] **R1 - Before 1 January 2027**, ask the audit team to confirm cohort 10 exists and covers 2027 first paediatric assessments. Check the 31 December / 1 January transition with synthetic cases. The [seed command](../epilepsy12/management/commands/seed.py) can generate the period. Track automation separately in [#1411](https://github.com/rcpch/rcpch-audit-engine/issues/1411).
- [ ] **R2 - Check submission reports** on the current release. Reproduce the Firefox organisational audit issue [#1329](https://github.com/rcpch/rcpch-audit-engine/issues/1329) and locked-case messaging [#1403](https://github.com/rcpch/rcpch-audit-engine/issues/1403). Establish whether either blocks the January submission.
- [ ] **R3 - Triage the [open issues](https://github.com/rcpch/rcpch-audit-engine/issues?q=is%3Aissue+is%3Aopen)**. Group duplicates, check reported fixes and identify the next action for each remaining issue. Baseline at review: 87 open issues, excluding PRs.

## After submission

- [ ] **R4 - Reduce the backlog to zero or near zero.** Work through confirmed defects in small, tested PRs. Link fixes and explain duplicate, obsolete or declined reports when closing them. Keep genuine unresolved issues open with a clear next action.

## House-Style Audit

Audit date: 16 November 2026. Reviewed `7faa2741` against [house style](https://github.com/pacharanero/house-style) for agent guidance, specs, scripts, repository presentation, documentation, CI, security, dependencies and clinical safety. The project already has short `s/` commands, SHA-pinned Actions and a PR check covering both pytest partitions. Keep Django and the existing Zensical deployment with the application. Rust release conventions do not apply.

### P1 - Safe maintenance

- [ ] **HS-1 - Verify the deployment runbook.** Compare the [deployment guide](../documentation/docs/development/deployment.md) with `s/ci` and `s/start-prod`. Record current Azure staging checks, migration ownership and a tested rollback procedure.
- [ ] **HS-2 - Confirm test isolation.** Verify that `s/ci` and `docker-compose.yml` use disposable database and notification targets during tests. Record a repeatable check that fails before pytest if targets are unsafe.
- [ ] **HS-3 - Make reporting routes easy to find.** Confirm the private security contact and clinical escalation route with RCPCH. Link them from root `SECURITY.md` and `SAFETY.md`, referring to the existing [intended use](../documentation/docs/legal/clinical-safety.md).

### P2 - After submission

- [ ] **HS-4 - Agree a formatting baseline.** Align `documentation/docs/development/code-style.md`, `requirements/requirements.txt` and PR checks on one formatter and a small lint ruleset. Verify it on changed files before any bulk formatting.
- [ ] **HS-5 - Review dependency updates.** `.github/dependabot.yml` covers Actions. Confirm who reviews Python, container and vendored browser updates and document the review cadence for each.
