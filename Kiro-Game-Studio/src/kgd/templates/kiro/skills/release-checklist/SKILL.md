---
name: release-checklist
description: Run a structured pre-release check before shipping a build. Use when preparing a release or milestone build. Produces a go/no-go checklist with a rollback plan. Pair with the release-manager agent.
---

# Release Checklist

No release without a rollback path. Pair with `#release-manager` and `#qa-lead`.

## Checklist

**Quality gate**
- [ ] All blocking tests pass; CI green on the release commit.
- [ ] Regression suite run; results recorded.
- [ ] Known issues documented with severity.

**Build**
- [ ] Reproducible build from a tagged commit.
- [ ] Version bumped per scheme; tag created.
- [ ] Artifacts named and stored.

**Content**
- [ ] Changelog / patch notes drafted from real changes (see `#patch-notes`).
- [ ] Strings localized for target locales (or limitation noted).
- [ ] No debug/cheat flags enabled in the release config.

**Safety**
- [ ] Rollback plan written and validated.
- [ ] Protected-branch and force-push checks respected.
- [ ] No secrets in the build or repo.

## Output

A filled checklist with a clear **go / no-go** and, if no-go, the blocking items.
The user makes the final ship call.

## Principle

Anything unchecked is a risk to name out loud, not to hide. Save to
`production/releases/<version>-checklist.md` after approval.
