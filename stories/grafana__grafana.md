### Grafana: negative clock values keep their sign, and Go durations validate like Go

> **Problem.** The `clocks` and `clockms` units printed `000ms` for -3600 seconds, and the Go duration validator rejected `1h30m` but accepted `abc5s` (issue #137878).
> **Fix.** Negatives are formatted by magnitude with an "ago" suffix, and the validator uses an anchored pattern that fails in linear time. Tightening the neighbouring validator would have broken `now-5m` in the time picker, so that matching stayed and a test pins it.
> **Result.** 13 new tests fail on the base. Merged in 27 days, +87 -5 over 4 files.
