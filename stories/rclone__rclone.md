### rclone: the mount's background downloader limits are now flags

> **Problem.** Streaming audio from a mount with `--vfs-cache-mode full` restarted its download thread every few seconds, because a 5 second idle limit and a 10 error limit were hard-coded (issue #10148).
> **Fix.** Two documented flags, `--vfs-cache-downloader-idle-time` and `--vfs-cache-downloader-max-errors`, with defaults equal to the old constants, so nothing changes unless set. Renamed to the family's flag prefix at the maintainer's request.
> **Result.** Two timer-based tests (50 ms limit, `assert.Eventually`). Merged in 21 days.
