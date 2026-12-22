# Epilepsy12 roadmap

Keep the service stable through the cohort 8 submission deadline on **12 January 2027 inclusive**. Defer major changes until the audit team confirms submission has finished. Prioritise submission blockers and urgent safety or security fixes. Use the intervening time for reproduction, tests, documentation and triage.

Legend: [x] done, [~] in progress, [ ] not started

## Quick notes and next actions

Add one line per action with the next unused `R` number and a GitHub link where available. Keep identifiers when moving items. Never renumber or reuse them.

- [x] **R1 - Confirm cohort 10 in production.** [#1529](https://github.com/rcpch/rcpch-audit-engine/pull/1529) covers first paediatric assessments from 1 January to 31 December 2027. The team verified cohort 10 in production and the year boundary tests passed.
- [x] **R2 - Check submission reports.** [#1531](https://github.com/rcpch/rcpch-audit-engine/pull/1531) went live on 21 December. Zero answers and edits during autosave survived refresh in Firefox and Chrome. Review locked-case messaging [#1403](https://github.com/rcpch/rcpch-audit-engine/issues/1403) after submission unless another report indicates a blocker.
- [ ] **R3 - Triage the [open issues](https://github.com/rcpch/rcpch-audit-engine/issues?q=is%3Aissue+is%3Aopen)**. Group duplicates, check reported fixes and identify the next action for each remaining issue. Baseline at review: 87 open issues, excluding PRs.

## December maintenance

Keep review findings and test details in the private tracker. Identifiers R9 to R21 are reserved there.

- [x] **R5 - Site changes.** [#1530](https://github.com/rcpch/rcpch-audit-engine/pull/1530) deployed on 21 December. Regression tests cover 12 routes.
- [~] **R6 - Lead sites.** Destination checks are live. Agree pending transfer responsibilities, notifications and corrections with the audit team following [#1524](https://github.com/rcpch/rcpch-audit-engine/issues/1524).
- [~] **R7 - Case actions.** [#1530](https://github.com/rcpch/rcpch-audit-engine/pull/1530) is live. Complete review and testing of the separate registration change.
- [x] **R8 - Staff account status.** [#1530](https://github.com/rcpch/rcpch-audit-engine/pull/1530) aligned account status checks in the edit form and user table.
- [x] **R22 - Automate annual cohort preparation.** [#1528](https://github.com/rcpch/rcpch-audit-engine/pull/1528) checks recruitment coverage weekly. [#1527](https://github.com/rcpch/rcpch-audit-engine/pull/1527) prepares a migration for review. The first approved run produced the cohort 10 migration.
- [~] **R31 - Investigate recurring server errors.** [#1533](https://github.com/rcpch/rcpch-audit-engine/pull/1533) fixed assessment centre selection on 22 December. Check for recurrence and investigate the remaining error groups with synthetic cases.
- [x] **R32 - Apply dependency updates.** Verified [Django 5.2.20](https://github.com/rcpch/rcpch-audit-engine/pull/1523) and [Docutils 0.23.1](https://github.com/rcpch/rcpch-audit-engine/pull/1532) in production.

## After submission

- [ ] **R4 - Reduce the backlog to zero or near zero.** Work through confirmed defects in small, tested PRs. Link fixes and explain duplicate, obsolete or declined reports when closing them. Keep genuine unresolved issues open with a clear next action.

### Assessment tests

Investigate the four expected failures in the [assessment tests](../epilepsy12/tests/model_tests/test_assessment.py). Run each with `--runxfail`, confirm the intended behaviour with the audit team and remove the marker once the regression test passes.

- [ ] **R23 - Future dates.** Test today and tomorrow with a fixed clock for all four services.
- [ ] **R24 - Referral and input order.** Check input before, on and after referral and reconcile the test description with its example.
- [ ] **R25 - Earliest valid dates.** Test date of birth and first paediatric assessment separately. Check that the fixture sets the assessment date on the registration.
- [ ] **R26 - Incomplete waiting times.** Agree what to show when either date is missing. Verify that users can save a partial record and complete it later.

### Production monitoring

- [ ] **R27 - Alert on elevated HTTP 5xx rates.** Set a threshold and minimum request volume. Test alert and recovery notifications.
- [ ] **R28 - Check availability externally.** Check the public sign-in page from outside Azure without credentials. Test outage and recovery notifications.
- [ ] **R29 - Build a production health dashboard.** Show availability, request volume, response times, HTTP status codes, deployments and when logs last arrived.
- [ ] **R30 - Track exceptions safely.** Group errors by type and release. Verify with synthetic cases that patient identifiers, clinical data, request bodies and credentials are excluded. Agree access and retention before enabling collection.

## House-Style Audit

Audit date: 16 November 2026. Reviewed `7faa2741` against [house style](https://github.com/pacharanero/house-style) for agent guidance, specs, scripts, repository presentation, documentation, CI, security, dependencies and clinical safety. The project already has short `s/` commands, SHA-pinned Actions and a PR check covering both pytest partitions. Keep Django and the existing Zensical deployment with the application. Rust release conventions do not apply.

### P1 - Safe maintenance

- [ ] **HS-1 - Verify the deployment runbook.** Compare the [deployment guide](../documentation/docs/development/deployment.md) with `s/ci` and `s/start-prod`. Record current Azure staging checks, migration ownership and a tested rollback procedure.
- [ ] **HS-2 - Confirm test isolation.** Verify that `s/ci` and `docker-compose.yml` use disposable database and notification targets during tests. Record a repeatable check that fails before pytest if targets are unsafe.
- [ ] **HS-3 - Make reporting routes easy to find.** Confirm the private security contact and clinical escalation route with RCPCH. Link them from root `SECURITY.md` and `SAFETY.md`, referring to the existing [intended use](../documentation/docs/legal/clinical-safety.md).

### P2 - After submission

- [ ] **HS-4 - Agree a formatting baseline.** Align `documentation/docs/development/code-style.md`, `requirements/requirements.txt` and PR checks on one formatter and a small lint ruleset. Verify it on changed files before any bulk formatting.
- [ ] **HS-5 - Review dependency updates.** `.github/dependabot.yml` covers Actions. Confirm who reviews Python, container and vendored browser updates and document the review cadence for each.
