### Podman: a bad --format fails before anything is mounted or written

- `podman mount --format=bogus` mounted the container, and `generate systemd --files` wrote the unit, before failing.
- `--format` is now validated before the engine call in `mount`, `image mount`, `generate systemd` and `system df`.
- Three end-to-end specs fail on the base and pass on a full build; merged in 3 days with two approvals.
