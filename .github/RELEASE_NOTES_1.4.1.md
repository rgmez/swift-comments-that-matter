## Summary

- Corrects background refresh comments to describe local app policy without unsupported OS scheduling or execution-budget guarantees.
- Defines nonpositive image-cache capacity as disabled storage and verifies access-based eviction and updates at capacity.
- Adds a reproducible DocC symbol-extension check, including nonempty parameter documentation, and two review cases based on the package’s former examples.

## Why this release

The examples should teach contracts that their code actually implements.
The local refresh predicate keeps its existing strict greater-than-15-minute
boundary. The cache now stores nothing for zero or negative capacity and promotes
cache hits to the most recently used position.

The DocC fixture compiles a stand-in client with no source documentation and
checks that the external abstract and parameter description reach the resolved
method page. A second review found and fixed an empty-description false positive;
the check now rejects both empty parameter descriptions and unresolved symbols.

## Compatibility

- No changes to installation paths, portable metadata, adapters, review instructions, or classifications.
- Cache behavior changes apply to the teaching example, not to a distributed framework API.
- The DocC smoke check requires macOS and Xcode command-line tools. It validates compiled documentation content and symbol resolution, not visual layout.
- Existing runtime requirements for the shielded-cleanup example remain unchanged.

## Validation

- Swift 6.4 compilation and local regressions passed for the existing behavior suite and the new refresh/cache boundaries.
- The valid DocC fixture passed; empty-description and unresolved-symbol controls were rejected.
- Two new review cases passed independent evaluation followed by primary review of the actual answers. The evaluator handled both cases in one batch; this is separate from automated CI.
- Markdown lint, local links, mirrored docs/examples, Python parsing, and workflow syntax passed.
- Discovery and project-scope copy installation passed for Codex, Claude Code, and Cursor using skills CLI 1.8.1 with telemetry disabled; all 21 installed package files matched source bytes. This verifies packaging, not reasoning in each host.
- Repository CI must pass before the tag and release are published, including the required macOS 27 cleanup job and the new DocC step.

Detailed results and limits are recorded in the [validation receipt](https://github.com/rgmez/swift-comments-that-matter/blob/v1.4.1/docs/audit/evidence/examples-docc-contracts.md).
