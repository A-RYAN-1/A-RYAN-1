### Prometheus Operator: bad Alertmanager and scrape config caught early

- Bug: duplicate time intervals and credential-less Webex receivers passed, then Alertmanager refused them.
- Fix: validation for both API versions, plus the Azure discovery fields it silently dropped.
- Result: three PRs merged, each change pinned by tests that fail without it.
