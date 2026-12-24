import Foundation

// Production-oriented rewrites that emphasize intent and risk.
// Retry spacing and upstream cache policy are illustrative application contracts.

final class BackgroundRefreshScheduler {
    // 1) NO COMMENT
    func scheduleNoComment(lastRunAt: Date?, now: Date = .init()) -> Bool {
        guard let lastRunAt else { return true }
        return now.timeIntervalSince(lastRunAt) > 15 * 60
    }

    // 2) BAD COMMENT
    /// This method decides if we should schedule a background refresh.
    func scheduleBadComment(lastRunAt: Date?, now: Date = .init()) -> Bool {
        scheduleNoComment(lastRunAt: lastRunAt, now: now)
    }

    // 3) GOOD COMMENT
    /// Applies a local retry interval; approval does not reserve background execution.
    func scheduleGoodComment(lastRunAt: Date?, now: Date = .init()) -> Bool {
        scheduleNoComment(lastRunAt: lastRunAt, now: now)
    }

    // 4) BEST COMMENT
    /// Constraint: the 15-minute threshold is app policy, not an OS scheduling or execution-budget guarantee.
    /// Assumption: the caller persists `lastRunAt` across launches and submits any request separately; this predicate does neither.
    func scheduleBestComment(lastRunAt: Date?, now: Date = .init()) -> Bool {
        scheduleNoComment(lastRunAt: lastRunAt, now: now)
    }
}

final class ResponseCache {
    private var values: [URL: Data] = [:]

    // 1) NO COMMENT
    func putNoComment(_ data: Data, for url: URL) {
        values[url] = data
    }

    // 2) BAD COMMENT
    /// This method stores response data in cache.
    func putBadComment(_ data: Data, for url: URL) {
        putNoComment(data, for: url)
    }

    // 3) GOOD COMMENT
    /// Stores raw response bytes; validation headers are handled by caller policy.
    func putGoodComment(_ data: Data, for url: URL) {
        putNoComment(data, for: url)
    }

    // 4) BEST COMMENT
    /// Assumption: caller has already validated cacheability (status code and policy headers).
    /// Side Effects: stale writes here can shadow fresher network responses until eviction.
    /// Why: cache policy is centralized upstream to keep this layer deterministic and testable.
    func putBestComment(_ data: Data, for url: URL) {
        putNoComment(data, for: url)
    }
}
