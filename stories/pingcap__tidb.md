### TiDB: SOUNDEX() now exists, matching MySQL byte for byte

- `SELECT SOUNDEX(name)` failed with "FUNCTION soundex does not exist", open since 2017, so MySQL migrations broke.
- One encoder with UTF-8, Latin-1 and binary modes, scalar and vectorized, all 256 leading bytes checked against MySQL.
- Merged in 19 days with two approvals; the reviewer independently re-ran 65,792 Latin-1 cases.
