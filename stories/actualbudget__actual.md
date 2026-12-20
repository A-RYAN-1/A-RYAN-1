### Actual Budget: bank sync outages now say what happened

- A SimpleFIN maintenance page showed as "An internal error occurred"; the client had no mapping for `SERVER_DOWN`.
- A new `server-down` sync status, carried from the account model to the error mapping, with its own banner.
- Three tests, one per layer, fail without the change and pass with it; typecheck clean, no migration.
