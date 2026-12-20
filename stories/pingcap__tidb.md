### TiDB: SOUNDEX() now exists, matching MySQL byte for byte

- Bug: `SELECT SOUNDEX(name)` failed with "function does not exist", open since 2017.
- Fix: one encoder for UTF-8, Latin-1 and binary, all 256 leading bytes checked against MySQL 8.0.46.
- Result: merged in 19 days with two approvals; the reviewer re-ran 65,792 cases.
