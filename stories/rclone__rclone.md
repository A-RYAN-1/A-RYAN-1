### rclone: the mount's background downloader limits are now flags

- Bug: streaming from a `--vfs-cache-mode full` mount restarted its downloader every few seconds.
- Fix: two flags for the hard-coded idle and error limits, defaults unchanged.
- Result: two timer-based tests; merged in 21 days after one naming round.
