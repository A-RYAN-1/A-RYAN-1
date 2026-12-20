### Prometheus Operator: bad Alertmanager and scrape config caught early

- The operator let through duplicate time intervals and credential-less Webex receivers that Alertmanager refused.
- Validation for both API versions, and the Azure discovery fields it dropped, written with the generator's helpers.
- Three PRs merged, each change pinned by tests that fail without it.
