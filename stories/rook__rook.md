### Rook: Vault transit engines mounted at any path

- SSE-S3 requests always went to `/v1/transit`, so a Vault transit engine mounted elsewhere failed with error -13.
- A new opt-in `VAULT_TRANSIT_BACKEND_PATH`, after a real RGW run showed reusing the old key broke existing stores.
- Five real RGW and Vault runs plus a seven-case unit test for both auth modes; merged in 15 days.
