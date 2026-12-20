### Grafana: negative clock values keep their sign

- Bug: `clocks` printed `000ms` for -3600 s, and the Go duration check rejected `1h30m`.
- Fix: negatives formatted by magnitude with "ago"; an anchored, linear-time validator.
- Result: 13 new tests fail on the base; merged in 27 days, +87 -5 over 4 files.
