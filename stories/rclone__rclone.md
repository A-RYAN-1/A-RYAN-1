### rclone: the mount's background downloader limits are now flags

- Audio streamed from a `--vfs-cache-mode full` mount stopped and restarted its download thread every few seconds.
- Two documented flags replace the hard-coded 5 second idle and 10 error limits, with the old values as defaults.
- Two timer-based tests with `assert.Eventually`; merged in 21 days after one naming round and one approval.
