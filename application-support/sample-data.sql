-- Local exercise for an empty SQLite session. Times are on 2026-12-18 in UTC.
-- Tables are temporary and disappear when the session closes.
CREATE TEMP TABLE access_events (
    id INTEGER PRIMARY KEY,
    time_utc TEXT NOT NULL,
    client_id TEXT NOT NULL,
    market TEXT NOT NULL,
    result TEXT NOT NULL,
    reason TEXT,
    latency_ms INTEGER NOT NULL CHECK (latency_ms >= 0)
);

-- Rows 1, 2 and 4 are the three denials from the exercise.
-- Row 3 gives a working market for comparison. Row 5 tests the end boundary.
INSERT INTO access_events
    (id, time_utc, client_id, market, result, reason, latency_ms)
VALUES
    (1, '2026-12-18 15:30:01', 'CLIENT-1042', 'US', 'DENIED',  'ACCESS_DENIED', 80),
    (2, '2026-12-18 15:30:02', 'CLIENT-2085', 'US', 'DENIED',  NULL,            90),
    (3, '2026-12-18 15:30:20', 'CLIENT-1042', 'CA', 'ALLOWED', NULL,            22),
    (4, '2026-12-18 15:32:15', 'CLIENT-1042', 'US', 'DENIED',  'ACCESS_DENIED', 60),
    (5, '2026-12-18 15:35:00', 'CLIENT-4170', 'US', 'DENIED',  'ACCESS_DENIED', 90);

-- A small illustrative snapshot. Only the reporting account is included.
-- An unmatched row for a different client means "unknown" in this sample.
CREATE TEMP TABLE entitlements (
    client_id TEXT NOT NULL,
    market TEXT NOT NULL,
    status TEXT NOT NULL,
    PRIMARY KEY (client_id, market)
);
INSERT INTO entitlements (client_id, market, status) VALUES
    ('CLIENT-1042', 'US', 'DISABLED'),
    ('CLIENT-1042', 'CA', 'ENABLED');
