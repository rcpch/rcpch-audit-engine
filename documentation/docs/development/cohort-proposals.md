# Annual recruitment proposal

The workflow implements option 1 of [#1411](https://github.com/rcpch/rcpch-audit-engine/issues/1411). On the fifth of each month or by manual dispatch from `live`, it migrates disposable PostGIS and rehearses one new migration if the next calendar year of recruitment starts within 90 days or is overdue. The Actions summary shows the proposed dates. CI has no production database credentials. A separate migration freezes the dates without changing the constants imported by historical migration 0063.

## Enable draft PRs

1. Create the `cohort-seeding` GitHub environment, restrict it to `live` and require audit maintainers as reviewers. Confirm Actions can create PRs. Environment protection is configured in GitHub, not by naming the environment in YAML.
2. Set the repository variable `COHORT_PROPOSALS_ENABLED=true` only after verifying these controls. Otherwise the workflow stops at preview. Dispatch it once to check reviewer notifications.
3. Check the preview against Django admin and confirm the dates with the audit team. Approval allows creation of a draft PR only. If `live` has moved, rerun the workflow. If an earlier proposal exists, review or reopen it. If publication failed after pushing the branch, open the PR manually from `automation/seed-cohort-N`.
4. Confirm organisation memberships separately. Check the proposed migration dependency and require successful tests before merging. GitHub may require a maintainer to approve bot-triggered checks or push a follow-up commit to start PR CI. Merge to `live` triggers ordinary deployment. Verify dates and visibility in admin afterwards.

The migration skips an existing cohort, including any manual deadline changes, and rejects a new overlapping period. Reversing it leaves the period in place to preserve references. Investigate differences with the audit team rather than forcing a reseed.
