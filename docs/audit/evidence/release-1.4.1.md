# v1.4.1 Release Validation

Local date: 2026-12-24 (Europe/Madrid). Base revision: `4e948bf704672dbb66aefdb797ed088bcf7de3e5`.

## Scope

This patch corrects the teaching examples and adds their regression checks.
The shared review instructions and portable metadata are unchanged from v1.4.0.
The [example validation receipt](examples-docc-contracts.md) records the source
hashes, the two manually evaluated cases, and the second-pass DocC correction.

## Local Release Checks

- Official skill validator passes with `license: MIT`. Metadata and the bundled license conform to the shared [Agent Skills specification](https://agentskills.io/specification).
- Markdown lint 0.50.0, local links, mirrored docs/examples, and `git diff --check` pass. Existing runtime and review checks were reused while their candidate hashes remained unchanged.
- Skills CLI 1.8.1 discovers the local candidate. Project-scope copy installation for Codex, Claude Code, and Cursor passes with telemetry disabled. All 21 package files in each documented installation destination match source bytes.
- Codex and Cursor share `.agents/skills/swift-comments-that-matter`; Claude Code uses `.claude/skills/swift-comments-that-matter` for the tested CLI version.
- Repository target remains the existing public `rgmez/swift-comments-that-matter` repository with the MIT license.

## Publication Gate And Limits

The candidate must pass repository CI before the tag and release are published,
including the required macOS 27 cleanup job and the new DocC check. Remote-source
discovery is checked after the push. GitHub release information and its CI link
record the publication result.

CLI installation proves packaging, not behavior in each host. No rendered DocC
visual QA or skills.sh catalogue-indexing claim is made. Preexisting adoption
drafts are excluded from this release. Raw logs remain outside the repository.

## Local Evidence Index

- `/private/tmp/swift-comments-v141-release-zikt9g21/discovery-local.log`
- `/private/tmp/swift-comments-v141-release-zikt9g21/install-local.log`
- `/private/tmp/swift-comments-v141-release-zikt9g21/installation-check.json`
- `/private/tmp/swift-comments-skill-format-7g5xp_i2/skill-validation.log`

Temporary project installations are disposable snapshots. No global installation
or agent configuration was changed by these smoke checks.
