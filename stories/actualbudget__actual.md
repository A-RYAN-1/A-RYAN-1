### Actual Budget: bank sync outages now say what happened

- Bug: a SimpleFIN maintenance page showed up as "An internal error occurred".
- Fix: a new `server-down` sync status, carried from the server error to its own banner.
- Result: three tests, one per layer, fail without the change; typecheck clean.
