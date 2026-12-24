# Example And DocC Contract Validation

## Candidate

Base revision: `4e948bf704672dbb66aefdb797ed088bcf7de3e5` (v1.4.0), with the pre-publication working-tree changes identified by the
hashes below. Review instructions in `SKILL.md` are unchanged.

## Results

- Swift 6.4 in Swift 6 mode on local macOS 26.7: all example files type-check; regressions pass for cancelled/failed publication, download sharing/replacement/retry, stream completion, local scheduling boundaries, disabled caches, access recency, and updates at capacity.
- Refresh behavior remains unchanged: an absent timestamp allows an attempt, 899/900 seconds do not, and 901 seconds do. The comments now describe app policy without unsupported OS guarantees.
- Cache policy is explicit: zero or negative capacity disables storage; positive capacity counts entries and cache hits update recency.
- The DocC smoke check compiles the stand-in client, resolves its external method documentation, and verifies both the abstract and the `orderID` parameter field in the symbol JSON. Swift source supplies neither description.
- A deliberately unresolved DocC target fails the check. Compiler and DocC warnings fail validation.
- A fresh independent evaluator handled the two new [review requests](../../../tests/skill-review/cases.md) in one batch, without the rubric. Primary review of the actual answers against the [acceptance criteria](../../../tests/skill-review/README.md) passed both cases: unsupported scheduling rationale stays unresolved, and the zero-capacity defect is reported separately from the maintained contract.
- Local Markdown links, Markdown lint 0.50.0, mirrored docs/examples, Python parsing, workflow YAML, and `git diff --check` pass.

## Second Pass

A focused second review reproduced one false positive: an empty `orderID`
parameter description was accepted because both the expected text and the
compiled field were empty. The checker now requires a nonempty description and
normalizes its surrounding whitespace. The fixture notes explicitly limit both
descriptions to single lines of plain text.

After the fix, the valid fixture passes; the empty-description and unresolved-
symbol variants both fail. The ten previous candidate hashes matched before
this correction. Swift sources, runtime tests, review cases, and review
instructions are unchanged, so their successful checks were reused. Markdown
lint, links, mirrored content, and diff checks were repeated for the final candidate.

Raw reproduction and control results:

- `/private/tmp/swift-comments-second-pass-57zolitk/empty-parameter.log` (false positive before the fix)
- `/private/tmp/swift-comments-second-pass-57zolitk/valid-after-fix.log`
- `/private/tmp/swift-comments-second-pass-57zolitk/empty-parameter-after-fix.log`
- `/private/tmp/swift-comments-second-pass-57zolitk/unresolved-symbol-after-fix.log`

## Limits And Delegation

The DocC check verifies compiled content and symbol resolution, not browser or
Quick Help appearance. The local runtime still skips the unchanged macOS 27
cleanup scenario; its earlier validation is not replaced by this run. At the end of local evaluation, the new CI step had not run remotely and no
release actions had been performed. Publication checks are recorded in the
[v1.4.1 release receipt](release-1.4.1.md).

`pattern_writer` (requested GPT-5.6 Luna) supplied the initial DocC scaffolding.
Its first run failed symbol resolution. The principal corrected the module/type
name collision, removed source documentation that could mask a failed extension,
and replaced broad JSON searches with checks of the resolved documentation fields.
The independent behavior evaluator was `/root/example_review_validation`, using
the inherited model configuration; its effective model was not separately recorded.

## Local Raw Evidence Index

Raw logs and evaluator responses remain outside the repository at:

- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/swift.log`
- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/docc.log`
- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/docc-unresolved.log`
- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/markdownlint.log` (empty output, successful lint)
- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/review-inputs.md`
- `/private/tmp/swift-comments-examples-evidence-5n6apxz3/review-responses.md`

Build executables, module caches, symbol graphs, and full DocC sites are
regenerable and removed by the validation scripts. Preexisting adoption drafts
are preserved and excluded from this candidate's scope.

## Candidate SHA-256

| File | SHA-256 |
| --- | --- |
| skills/swift-comments-that-matter/examples/better-comments.swift | e0d689ee67f30f11390cfd80c43a31902746cf5c61e8bf8f64c0e68eddbe1cb1 |
| skills/swift-comments-that-matter/examples/invariants.swift | c129492a6070e56a0caa30ebe179e4ab5b6e115959a5ccf279636548ce38a2c5 |
| tests/example-contracts.swift | 2a3b75382700ed9615ceb5f9b526096f54201333753cdcffc24681b4fa40bd86 |
| scripts/check_swift_examples.py | 39c5cb8d30177df3a29daf641b56de00896dfc61d82ca98008b7c591e75858fc |
| scripts/check_docc_examples.py | 8197ba2a8c1a26ce8969369e8109d888da9f15e385d156921aaf23b8012dfc93 |
| tests/docc/OrdersClient.swift | 4c9abd4c0ba75498722b4e0c2af7e4e551325c57f256c4163f899ff413f9e85d |
| tests/docc/OrdersClient.docc/Submit.md | 21dd3f70871c995af9cf9d18a3668803b190b93be3cb140522f5d1def633617d |
| tests/skill-review/cases.md | fbd4be5a69af693450bcf0ba7af8ce792f486bb0d10efc06f99ab773cf1469aa |
| tests/skill-review/README.md | b29dc02c8ba65a23d945d15de1b41d3d64c85f22377ed80ea8abe6510752dd6e |
| .github/workflows/docs-checks.yml | 550ab40ee46a0f341d8759ce1d477c6444a75c4b42e78281525a573a27f1ef7f |
| tests/docc/README.md | 72f6a5ff22c32a28a8ea326c648677efeebd1e2388a2fe58a48f28da4dbf09a8 |
