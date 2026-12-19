### TiDB: SOUNDEX() now exists, matching MySQL byte for byte

> **Problem.** `SELECT SOUNDEX(name)` failed with "FUNCTION soundex does not exist" (issue #3930, open since 2017), so a MySQL migration using it broke. An earlier attempt had been closed unmerged.
> **Fix.** One encoder with three modes (UTF-8, Latin-1 bytes, binary), scalar and vectorized. A reviewer caught my first Latin-1 rule as a mismatch, so I tested all 256 leading bytes against a real MySQL 8.0.46.
> **Result.** Merged in 19 days with two approvals, over 12 files. The reviewer re-ran 65,792 Latin-1 cases independently.
