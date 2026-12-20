### Podman: a bad --format fails before anything is mounted or written

- Bug: `podman mount --format=bogus` mounted the container before reporting the error.
- Fix: `--format` validated before the engine call in four commands.
- Result: three end-to-end specs fail on the base; merged in 3 days with two approvals.
