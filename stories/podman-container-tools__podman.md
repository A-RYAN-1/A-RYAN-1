### Podman: a bad --format is rejected before anything is mounted or written

- Failure: four commands checked `--format` only after calling the engine, so `podman mount --format=bogus` mounted the container and `generate systemd --files` wrote the unit file before reporting the error (issue #30275).
- Fix: validation moved ahead of the engine call in `mount`, `image mount`, `generate systemd` and `system df`, following the pattern of the reference commands; a sweep of `cmd/podman` found one more match that I left alone because its check runs after a read-only call.
- Result: three end-to-end specs that assert no mount and no file remain fail on the base and pass on a full build; merged in 3 days after one changes-requested round and two approvals. [PR #30278](https://github.com/podman-container-tools/podman/pull/30278)
