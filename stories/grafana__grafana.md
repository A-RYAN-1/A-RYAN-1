### Grafana: negative clock values keep their sign

- The `clocks` units printed `000ms` for -3600 s, and the Go duration validator rejected `1h30m` but accepted `abc5s`.
- Negatives now format by magnitude with an "ago" suffix; the validator uses an anchored, linear-time pattern.
- 13 new tests fail on the base; merged in 27 days with the owning team's approval, +87 -5 over 4 files.
