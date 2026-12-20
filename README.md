<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Aryan Deshmukh, full stack developer with a backend focus, Pune" src="assets/banner-light.svg" width="100%">
</picture>

<br>

[**Portfolio**](https://a-ryan-1.github.io/Portfolio-Website/) &nbsp;|&nbsp; [**Open source**](https://a-ryan-1.github.io/oss/) &nbsp;|&nbsp; [**Projects**](https://a-ryan-1.github.io/builds/) &nbsp;|&nbsp; [**Writing**](https://a-ryan-1.github.io/blogs/) &nbsp;|&nbsp; [**LinkedIn**](https://www.linkedin.com/in/aryan-deshmukh-793840259/) &nbsp;|&nbsp; [**Medium**](https://medium.com/@aryan0deshmukh) &nbsp;|&nbsp; [**LeetCode**](https://leetcode.com/u/DarKKKKKnight/)

</div>

## About

I am a full stack developer with a backend focus at Josh Software in Pune, working on a production IoT water-metering and utility-billing platform. Meter readings arrive over MQTT into a Go service, a Ruby on Rails API turns them into bills and reports, a React website serves admins and a Flutter app serves residents, all on AWS. I own billing and payments, run production releases and build the reports operations uses to find faulty meters. My best stories come from production debugging, so I write them up.

Joined as an intern in January 2026 and converted to full-time in six months. B.Tech in Computer Engineering (Honours in Cyber Security), CGPA 9.26.

<!-- numbers:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <img alt="31 open-source PRs merged, 721 LeetCode problems solved, 7 engineering posts, 9 projects live" src="assets/numbers-light.svg" width="100%">
</picture>
<!-- numbers:end -->

## What I work with

| | |
|---|---|
| **Languages** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Ruby](https://img.shields.io/badge/Ruby-CC342D?style=flat-square&logo=ruby&logoColor=white) ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white) |
| **Backend** | ![Rails](https://img.shields.io/badge/Rails-D30001?style=flat-square&logo=rubyonrails&logoColor=white) ![Gin](https://img.shields.io/badge/Gin-008ECF?style=flat-square&logo=gin&logoColor=white) ![REST APIs](https://img.shields.io/badge/REST_APIs-444444?style=flat-square) ![Sidekiq](https://img.shields.io/badge/Sidekiq-B1003E?style=flat-square&logo=sidekiq&logoColor=white) ![RSpec](https://img.shields.io/badge/RSpec-CC342D?style=flat-square) ![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white) |
| **Frontend** | ![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white) ![Redux-Saga](https://img.shields.io/badge/Redux--Saga-764ABC?style=flat-square&logo=reduxsaga&logoColor=white) ![Zustand](https://img.shields.io/badge/Zustand-443E38?style=flat-square) ![TanStack Query](https://img.shields.io/badge/TanStack_Query-FF4154?style=flat-square&logo=reactquery&logoColor=white) |
| **Data** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![TimescaleDB](https://img.shields.io/badge/TimescaleDB-FDB515?style=flat-square&logo=timescale&logoColor=black) ![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) |
| **Cloud and DevOps** | ![AWS EC2, S3, SES](https://img.shields.io/badge/AWS_EC2,_S3,_SES-232F3E?style=flat-square&logo=amazonwebservices&logoColor=FF9900) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![nginx](https://img.shields.io/badge/nginx-009639?style=flat-square&logo=nginx&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![systemd](https://img.shields.io/badge/systemd-30D475?style=flat-square) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white) |

## Problem solving

Mostly easy and medium problems in C++, updated daily from my [LeetCode profile](https://leetcode.com/u/DarKKKKKnight/).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/leetcode-dark.svg">
  <img alt="LeetCode progress" src="assets/leetcode-light.svg" width="100%">
</picture>

## Selected fixes

Upstream fixes, each reproduced before claiming it, with the evidence in the PR.

<!-- fixes:start -->
### Grafana: negative clock values keep their sign, and Go durations validate like Go

- Failure: the `clocks` and `clockms` units printed `000ms` for -3600 seconds because negatives took the under-one-second branch, and the Go duration validator rejected `1h30m` while accepting `abc5s` (issue #137878).
- Fix: negatives are formatted by magnitude with an "ago" suffix, like the sibling formats, and the validator uses an anchored pattern that fails in linear time. A review of my own diff showed that tightening the neighbouring Grafana validator would break `now-5m` in the time picker, so that matching stayed and a test pins it.
- Result: 13 new tests fail on the base; merged in 27 days after the maintainer's two notes (a real timing assertion) and the owning team's approval, +87 -5 over 4 files. [PR #137887](https://github.com/grafana/grafana/pull/137887) [PR #137887](https://github.com/grafana/grafana/pull/137887)

### rclone: the mount's background downloader limits are now flags

- Failure: streaming audio from a mount with `--vfs-cache-mode full` stopped and restarted its download thread every few seconds, because a 5 second idle limit and a 10 error limit were hard-coded in the downloader (issue #10148); a broken backend could also freeze a mount for minutes.
- Fix: two documented flags, `--vfs-cache-downloader-idle-time` and `--vfs-cache-downloader-max-errors`, carried through the existing VFS options struct, with defaults equal to the old constants so nothing changes unless set. The maintainer asked for the family's flag prefix, so I renamed them.
- Result: two timer-based tests (50 ms limit, `assert.Eventually`), merged in 21 days after one naming round and one approval. [PR #10171](https://github.com/rclone/rclone/pull/10171)

### TiDB: SOUNDEX() now exists, matching MySQL byte for byte

- Failure: `SELECT SOUNDEX(name)` failed with "FUNCTION soundex does not exist" (issue #3930, open since 2017), so a MySQL migration with SOUNDEX in a query broke outright. An earlier attempt had been closed unmerged.
- Fix: one encoder with three modes (UTF-8 characters, Latin-1 bytes, binary) chosen once when the signature is built, scalar and vectorized. A reviewer caught my first Latin-1 rule as a mismatch, so I read MySQL's own character table and tested all 256 leading bytes against a real MySQL 8.0.46.
- Result: merged in 19 days with two approvals, 12 files; the reviewer re-ran 65,792 Latin-1 cases independently, and a maintainer wrote the companion test PR. [PR #72222](https://github.com/pingcap/tidb/pull/72222)
<!-- fixes:end -->

## Contributions

<!-- logos:start -->
<p align="center">
  <a href="https://github.com/grafana/grafana"><img src="https://github.com/grafana.png?size=64" width="48" height="48" alt="grafana" title="grafana"></a>
  <a href="https://github.com/rclone/rclone"><img src="https://github.com/rclone.png?size=64" width="48" height="48" alt="rclone" title="rclone"></a>
  <a href="https://github.com/pingcap/tidb"><img src="https://github.com/pingcap.png?size=64" width="48" height="48" alt="tidb" title="tidb"></a>
  <a href="https://github.com/podman-container-tools/podman"><img src="https://github.com/podman-container-tools.png?size=64" width="48" height="48" alt="podman" title="podman"></a>
  <a href="https://github.com/actualbudget/actual"><img src="https://github.com/actualbudget.png?size=64" width="48" height="48" alt="actual" title="actual"></a>
  <a href="https://github.com/cert-manager/cert-manager"><img src="https://github.com/cert-manager.png?size=64" width="48" height="48" alt="cert-manager" title="cert-manager"></a>
  <a href="https://github.com/rook/rook"><img src="https://github.com/rook.png?size=64" width="48" height="48" alt="rook" title="rook"></a>
  <a href="https://github.com/hluk/CopyQ"><img src="https://github.com/hluk.png?size=64" width="48" height="48" alt="CopyQ" title="CopyQ"></a>
  <a href="https://github.com/invoiceninja/invoiceninja"><img src="https://github.com/invoiceninja.png?size=64" width="48" height="48" alt="invoiceninja" title="invoiceninja"></a>
  <a href="https://github.com/prometheus-operator/prometheus-operator"><img src="https://github.com/prometheus-operator.png?size=64" width="48" height="48" alt="Prometheus Operator" title="Prometheus Operator"></a>
  <a href="https://github.com/kubernetes-sigs/external-dns"><img src="https://github.com/kubernetes-sigs.png?size=64" width="48" height="48" alt="external-dns" title="external-dns"></a>
  <a href="https://github.com/concourse/concourse"><img src="https://github.com/concourse.png?size=64" width="48" height="48" alt="concourse" title="concourse"></a>
  <a href="https://github.com/vektra/mockery"><img src="https://github.com/vektra.png?size=64" width="48" height="48" alt="mockery" title="mockery"></a>
  <a href="https://github.com/tortoise/tortoise-orm"><img src="https://github.com/tortoise.png?size=64" width="48" height="48" alt="tortoise-orm" title="tortoise-orm"></a>
  <a href="https://github.com/RubyMoney/money-rails"><img src="https://github.com/RubyMoney.png?size=64" width="48" height="48" alt="money-rails" title="money-rails"></a>
  <a href="https://github.com/sustainable-computing-io/kepler"><img src="https://github.com/sustainable-computing-io.png?size=64" width="48" height="48" alt="Kepler" title="Kepler"></a>
  <a href="https://github.com/ONEARMY/community-platform"><img src="https://github.com/ONEARMY.png?size=64" width="48" height="48" alt="community-platform" title="community-platform"></a>
  <a href="https://github.com/rubyforgood/casa"><img src="https://github.com/rubyforgood.png?size=64" width="48" height="48" alt="casa" title="casa"></a>
</p>
<!-- logos:end -->

<!-- contrib:start -->
| # | Project | What it is | Merged PRs | Stars |
|---|---|---|---|---|
| 1 | [grafana](https://github.com/grafana/grafana) | The open and composable observability and data visualization platform. Visualize... | [#137887](https://github.com/grafana/grafana/pull/137887) | ![stars](https://img.shields.io/github/stars/grafana/grafana?style=flat-square&logo=github&color=lightgrey) |
| 2 | [rclone](https://github.com/rclone/rclone) | "rsync for cloud storage" - Google Drive, S3, Dropbox, Backblaze B2, One Drive, Swift,... | [#10171](https://github.com/rclone/rclone/pull/10171) | ![stars](https://img.shields.io/github/stars/rclone/rclone?style=flat-square&logo=github&color=lightgrey) |
| 3 | [tidb](https://github.com/pingcap/tidb) | TiDB is built for agentic workloads that grow unpredictably, with ACID guarantees and... | [#72222](https://github.com/pingcap/tidb/pull/72222) | ![stars](https://img.shields.io/github/stars/pingcap/tidb?style=flat-square&logo=github&color=lightgrey) |
| 4 | [podman](https://github.com/podman-container-tools/podman) | Podman: A tool for managing OCI containers and pods. | [#30278](https://github.com/podman-container-tools/podman/pull/30278) | ![stars](https://img.shields.io/github/stars/podman-container-tools/podman?style=flat-square&logo=github&color=lightgrey) |
| 5 | [actual](https://github.com/actualbudget/actual) | Local-first personal finance and budgeting app (TypeScript) | [#9299](https://github.com/actualbudget/actual/pull/9299) | ![stars](https://img.shields.io/github/stars/actualbudget/actual?style=flat-square&logo=github&color=lightgrey) |
| 6 | [cert-manager](https://github.com/cert-manager/cert-manager) | Automatically provision and manage TLS certificates in Kubernetes | [#9463](https://github.com/cert-manager/cert-manager/pull/9463) | ![stars](https://img.shields.io/github/stars/cert-manager/cert-manager?style=flat-square&logo=github&color=lightgrey) |
| 7 | [rook](https://github.com/rook/rook) | Storage Orchestration for Kubernetes | [#18598](https://github.com/rook/rook/pull/18598) [#18727](https://github.com/rook/rook/pull/18727) | ![stars](https://img.shields.io/github/stars/rook/rook?style=flat-square&logo=github&color=lightgrey) |
| 8 | [CopyQ](https://github.com/hluk/CopyQ) | Clipboard manager with advanced features (C++, Qt) | [#3732](https://github.com/hluk/CopyQ/pull/3732) [#3733](https://github.com/hluk/CopyQ/pull/3733) | ![stars](https://img.shields.io/github/stars/hluk/CopyQ?style=flat-square&logo=github&color=lightgrey) |
| 9 | [invoiceninja](https://github.com/invoiceninja/invoiceninja) | A source-available invoice, quote, project and time-tracking app built with Laravel | [#13402](https://github.com/invoiceninja/invoiceninja/pull/13402) | ![stars](https://img.shields.io/github/stars/invoiceninja/invoiceninja?style=flat-square&logo=github&color=lightgrey) |
| 10 | [Prometheus Operator](https://github.com/prometheus-operator/prometheus-operator) | Kubernetes operator for Prometheus and Alertmanager | [#8896](https://github.com/prometheus-operator/prometheus-operator/pull/8896) [#8897](https://github.com/prometheus-operator/prometheus-operator/pull/8897) [#8898](https://github.com/prometheus-operator/prometheus-operator/pull/8898) | ![stars](https://img.shields.io/github/stars/prometheus-operator/prometheus-operator?style=flat-square&logo=github&color=lightgrey) |
| 11 | [external-dns](https://github.com/kubernetes-sigs/external-dns) | Configure external DNS servers dynamically from Kubernetes resources | [#6827](https://github.com/kubernetes-sigs/external-dns/pull/6827) | ![stars](https://img.shields.io/github/stars/kubernetes-sigs/external-dns?style=flat-square&logo=github&color=lightgrey) |
| 12 | [concourse](https://github.com/concourse/concourse) | Concourse is a container-based automation system written in Go. It's mostly used for... | [#9792](https://github.com/concourse/concourse/pull/9792) | ![stars](https://img.shields.io/github/stars/concourse/concourse?style=flat-square&logo=github&color=lightgrey) |
| 13 | [mockery](https://github.com/vektra/mockery) | A mock code autogenerator for Go | [#1207](https://github.com/vektra/mockery/pull/1207) | ![stars](https://img.shields.io/github/stars/vektra/mockery?style=flat-square&logo=github&color=lightgrey) |
| 14 | [tortoise-orm](https://github.com/tortoise/tortoise-orm) | Familiar asyncio ORM for python, built with relations in mind | [#2387](https://github.com/tortoise/tortoise-orm/pull/2387) | ![stars](https://img.shields.io/github/stars/tortoise/tortoise-orm?style=flat-square&logo=github&color=lightgrey) |
| 15 | [money-rails](https://github.com/RubyMoney/money-rails) | Integration of RubyMoney - Money with Rails | [#790](https://github.com/RubyMoney/money-rails/pull/790) | ![stars](https://img.shields.io/github/stars/RubyMoney/money-rails?style=flat-square&logo=github&color=lightgrey) |
| 16 | [Kepler](https://github.com/sustainable-computing-io/kepler) | Energy use per Kubernetes pod and container, as Prometheus metrics | [#2584](https://github.com/sustainable-computing-io/kepler/pull/2584) [#2591](https://github.com/sustainable-computing-io/kepler/pull/2591) [#2592](https://github.com/sustainable-computing-io/kepler/pull/2592) [#2641](https://github.com/sustainable-computing-io/kepler/pull/2641) [#2709](https://github.com/sustainable-computing-io/kepler/pull/2709) | ![stars](https://img.shields.io/github/stars/sustainable-computing-io/kepler?style=flat-square&logo=github&color=lightgrey) |
| 17 | [community-platform](https://github.com/ONEARMY/community-platform) | Precious Plastic community platform (React, TypeScript) | [#4946](https://github.com/ONEARMY/community-platform/pull/4946) [#4950](https://github.com/ONEARMY/community-platform/pull/4950) [#4954](https://github.com/ONEARMY/community-platform/pull/4954) [#5039](https://github.com/ONEARMY/community-platform/pull/5039) [#5071](https://github.com/ONEARMY/community-platform/pull/5071) [#5125](https://github.com/ONEARMY/community-platform/pull/5125) | ![stars](https://img.shields.io/github/stars/ONEARMY/community-platform?style=flat-square&logo=github&color=lightgrey) |
| 18 | [casa](https://github.com/rubyforgood/casa) | Multi-tenant case management for CASA child-advocacy programs (Ruby on Rails) | [#7319](https://github.com/rubyforgood/casa/pull/7319) | ![stars](https://img.shields.io/github/stars/rubyforgood/casa?style=flat-square&logo=github&color=lightgrey) |
<!-- contrib:end -->

### Fixes that landed through another contributor

A fix of mine merged into another contributor's branch of a project. It is not counted above until their pull request reaches the main repository.

<!-- landed:start -->
| Our fix | Handed to | Upstream PR | Status |
|---|---|---|---|
| fix(kube): confirm deletes off the watcher event goroutine | [Bisman-Singh/helm#1](https://github.com/Bisman-Singh/helm/pull/1) | [helm/helm#32608](https://github.com/helm/helm/pull/32608) | in review |
| fix(kube): treat uncomputable status as current in the generic reader | [biagiopietro/helm#1](https://github.com/biagiopietro/helm/pull/1) | [helm/helm#32616](https://github.com/helm/helm/pull/32616) | in review |
| test(kube): give the CRD wait tests a scheme of their own | [biagiopietro/helm#2](https://github.com/biagiopietro/helm/pull/2) | [helm/helm#32616](https://github.com/helm/helm/pull/32616) | in review |
| eth/filters, rpc: tell push subscribers that they missed events | [kutluhaneth46/bera-geth#1](https://github.com/kutluhaneth46/bera-geth/pull/1) | [ethereum/go-ethereum#36258](https://github.com/ethereum/go-ethereum/pull/36258) | in review |
<!-- landed:end -->

<!-- open:start -->
Open now: [ollama #19363](https://github.com/ollama/ollama/pull/19363), [ComfyUI #18584](https://github.com/Comfy-Org/ComfyUI/pull/18584), [next.js #101804 (+1)](https://github.com/vercel/next.js/pull/101804), [grafana #140807 (+1)](https://github.com/grafana/grafana/pull/140807), [litellm #50038 (+1)](https://github.com/BerriAI/litellm/pull/50038), [rclone #10183](https://github.com/rclone/rclone/pull/10183) and [25 more](https://github.com/pulls?q=is%3Apr+is%3Aopen+draft%3Afalse+author%3AA-RYAN-1+-user%3AA-RYAN-1).
<!-- open:end -->

---

## Reference code for AI agents

<!-- xerj:start -->
My merged work is indexed in the [XERJ Corpus Hub](https://hub.xerj.org/contributors/A-RYAN-1) as worked reference code for AI coding agents: [CopyQ](https://github.com/hluk/CopyQ).
<!-- xerj:end -->

---

## Writing

Production bugs, written as stories with the measured fix.

<!-- writing:start -->
- [What Claude Code’s Worktree Isolation Actually Isolates](https://medium.com/@aryan0deshmukh/what-claude-codes-worktree-isolation-actually-isolates-b37008a953de): A lock that lasts as long as the session
- [A Worktree Is Not a Cheaper Clone](https://medium.com/@aryan0deshmukh/a-worktree-is-not-a-cheaper-clone-032c921cd500): One branch lives in one place
- [size-4 Is Not 16 Pixels](https://medium.com/@aryan0deshmukh/size-4-is-not-16-pixels-58d69e9c15f1): The compiled CSS was byte-identical at every spacing value. The icon still rendered 20px instead of 16px.
- [The Line git blame Can’t See](https://medium.com/@aryan0deshmukh/the-line-git-blame-cant-see-b151afd654f1): git blame tells you who touched a line last. For a line that’s already been deleted, it has no answer at all.
- [The Fix That Only Reached Half the Server](https://medium.com/@aryan0deshmukh/the-fix-that-only-reached-half-the-server-942aeb0665ac): We fixed a config file, restarted the app and watched one feature recover. The other kept failing for a day and a half.
- [The Restart Command That Only Worked When a Human Typed It](https://medium.com/@aryan0deshmukh/the-restart-command-that-only-worked-when-a-human-typed-it-941d30319d22): A supervisor noticed the crash, ran the restart and failed every time. The command was right. The shell it ran in was not.
<!-- writing:end -->

## Get in touch

I am happy to talk about backend systems, IoT data pipelines and open source. The fastest way is [LinkedIn](https://www.linkedin.com/in/aryan-deshmukh-793840259/).
