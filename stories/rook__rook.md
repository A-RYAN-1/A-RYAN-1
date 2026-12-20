### Rook: Vault transit engines mounted at any path

- Bug: SSE-S3 always used `/v1/transit`, so other mount paths failed with error -13.
- Fix: a new opt-in `VAULT_TRANSIT_BACKEND_PATH`, so existing stores render the same flags.
- Result: five real RGW and Vault runs plus a seven-case unit test; merged in 15 days.
