### Grafana: negative clock values keep their sign, and Go durations validate like Go

- Failure: the `clocks` and `clockms` units printed `000ms` for -3600 seconds because negatives took the under-one-second branch, and the Go duration validator rejected `1h30m` while accepting `abc5s` (issue #137878).
- Fix: negatives are formatted by magnitude with an "ago" suffix, like the sibling formats, and the validator uses an anchored pattern that fails in linear time. A review of my own diff showed that tightening the neighbouring Grafana validator would break `now-5m` in the time picker, so that matching stayed and a test pins it.
- Result: 13 new tests fail on the base; merged in 27 days after the maintainer's two notes (a real timing assertion) and the owning team's approval, +87 -5 over 4 files. [PR #137887](https://github.com/grafana/grafana/pull/137887)
