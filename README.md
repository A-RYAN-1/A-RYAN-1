<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Aryan Deshmukh, full stack developer with a backend focus, Pune" src="assets/banner-light.svg" width="100%">
</picture>

<br>

[**Portfolio**](https://a-ryan-1.github.io/Portfolio-Website/) &nbsp;|&nbsp; [**Open source**](https://a-ryan-1.github.io/oss/) &nbsp;|&nbsp; [**Projects**](https://a-ryan-1.github.io/builds/) &nbsp;|&nbsp; [**Writing**](https://a-ryan-1.github.io/blogs/) &nbsp;|&nbsp; [**LinkedIn**](https://www.linkedin.com/in/aryan-deshmukh-793840259/) &nbsp;|&nbsp; [**Medium**](https://medium.com/@aryan0deshmukh) &nbsp;|&nbsp; [**LeetCode**](https://leetcode.com/u/DarKKKKKnight/)

</div>

## About

I am a full stack developer with a backend focus at Josh Software in Pune, working on a production IoT water-metering and utility-billing platform. Meter readings arrive over MQTT into a Go service, a Ruby on Rails API turns them into bills and reports, a React website serves admins and a Flutter app serves residents, all on AWS. I own billing and payments, run production releases and build the reports operations uses to find faulty meters.

<!-- numbers:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <img alt="52 open-source PRs merged, 722 LeetCode problems solved, 8 engineering posts, 10 projects live" src="assets/numbers-light.svg" width="100%">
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

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/leetcode-dark.svg">
  <img alt="LeetCode progress" src="assets/leetcode-light.svg" width="100%">
</picture>

## Selected fixes

Upstream fixes, each reproduced before claiming it, with the evidence in the PR.

<!-- fixes:start -->
<table>
<tr>
<td align="center" valign="top" width="96"><a href="https://github.com/grafana/grafana"><img src="https://github.com/grafana.png?size=80" width="44" height="44" alt="grafana"></a><br><sub>merged</sub><br><sub><b>Dec 2026</b></sub></td>
<td valign="top"><b>Grafana: negative clock values keep their sign</b><ul><li>The <code>clocks</code> units printed <code>000ms</code> for -3600 s, and the Go duration validator rejected <code>1h30m</code> but accepted <code>abc5s</code>.</li><li>Negatives now format by magnitude with an "ago" suffix; the validator uses an anchored, linear-time pattern.</li><li>13 new tests fail on the base; merged in 27 days with the owning team's approval, +87 -5 over 4 files. <a href="https://github.com/grafana/grafana/pull/137887">PR #137887</a></li></ul></td>
</tr>
<tr>
<td align="center" valign="top" width="96"><a href="https://github.com/rclone/rclone"><img src="https://github.com/rclone.png?size=80" width="44" height="44" alt="rclone"></a><br><sub>merged</sub><br><sub><b>Nov 2026</b></sub></td>
<td valign="top"><b>rclone: the mount's background downloader limits are now flags</b><ul><li>Audio streamed from a <code>--vfs-cache-mode full</code> mount stopped and restarted its download thread every few seconds.</li><li>Two documented flags replace the hard-coded 5 second idle and 10 error limits, with the old values as defaults.</li><li>Two timer-based tests with <code>assert.Eventually</code>; merged in 21 days after one naming round and one approval. <a href="https://github.com/rclone/rclone/pull/10171">PR #10171</a></li></ul></td>
</tr>
<tr>
<td align="center" valign="top" width="96"><a href="https://github.com/pingcap/tidb"><img src="https://github.com/pingcap.png?size=80" width="44" height="44" alt="tidb"></a><br><sub>merged</sub><br><sub><b>Nov 2026</b></sub></td>
<td valign="top"><b>TiDB: SOUNDEX() now exists, matching MySQL byte for byte</b><ul><li><code>SELECT SOUNDEX(name)</code> failed with "FUNCTION soundex does not exist", open since 2017, so MySQL migrations broke.</li><li>One encoder with UTF-8, Latin-1 and binary modes, scalar and vectorized, all 256 leading bytes checked against MySQL.</li><li>Merged in 19 days with two approvals; the reviewer independently re-ran 65,792 Latin-1 cases. <a href="https://github.com/pingcap/tidb/pull/72222">PR #72222</a></li></ul></td>
</tr>
</table>
<!-- fixes:end -->

## Contributions

<!-- logos:start -->
<p align="center">
  <a href="https://github.com/grafana/grafana"><img src="https://github.com/grafana.png?size=64" width="48" height="48" alt="grafana" title="grafana"></a>
  <a href="https://github.com/rclone/rclone"><img src="https://github.com/rclone.png?size=64" width="48" height="48" alt="rclone" title="rclone"></a>
  <a href="https://github.com/pingcap/tidb"><img src="https://github.com/pingcap.png?size=64" width="48" height="48" alt="tidb" title="tidb"></a>
  <a href="https://github.com/podman-container-tools/podman"><img src="https://github.com/podman-container-tools.png?size=64" width="48" height="48" alt="podman" title="podman"></a>
  <a href="https://github.com/actualbudget/actual"><img src="https://github.com/actualbudget.png?size=64" width="48" height="48" alt="actual" title="actual"></a>
  <a href="https://github.com/magic-wormhole/magic-wormhole"><img src="https://github.com/magic-wormhole.png?size=64" width="48" height="48" alt="magic-wormhole" title="magic-wormhole"></a>
  <a href="https://github.com/cert-manager/cert-manager"><img src="https://github.com/cert-manager.png?size=64" width="48" height="48" alt="cert-manager" title="cert-manager"></a>
  <a href="https://github.com/rook/rook"><img src="https://github.com/rook.png?size=64" width="48" height="48" alt="rook" title="rook"></a>
  <a href="https://github.com/hluk/CopyQ"><img src="https://github.com/hluk.png?size=64" width="48" height="48" alt="CopyQ" title="CopyQ"></a>
  <a href="https://github.com/invoiceninja/invoiceninja"><img src="https://github.com/invoiceninja.png?size=64" width="48" height="48" alt="invoiceninja" title="invoiceninja"></a>
  <a href="https://github.com/prometheus-operator/prometheus-operator"><img src="https://github.com/prometheus-operator.png?size=64" width="48" height="48" alt="Prometheus Operator" title="Prometheus Operator"></a>
  <a href="https://github.com/kubernetes-sigs/external-dns"><img src="https://github.com/kubernetes-sigs.png?size=64" width="48" height="48" alt="external-dns" title="external-dns"></a>
  <a href="https://github.com/golang/tools"><img src="https://github.com/golang.png?size=64" width="48" height="48" alt="tools" title="tools"></a>
  <a href="https://github.com/concourse/concourse"><img src="https://github.com/concourse.png?size=64" width="48" height="48" alt="concourse" title="concourse"></a>
  <a href="https://github.com/vektra/mockery"><img src="https://github.com/vektra.png?size=64" width="48" height="48" alt="mockery" title="mockery"></a>
  <a href="https://github.com/agones-dev/agones"><img src="https://github.com/agones-dev.png?size=64" width="48" height="48" alt="agones" title="agones"></a>
  <a href="https://github.com/tortoise/tortoise-orm"><img src="https://github.com/tortoise.png?size=64" width="48" height="48" alt="tortoise-orm" title="tortoise-orm"></a>
  <a href="https://github.com/jwt/ruby-jwt"><img src="https://github.com/jwt.png?size=64" width="48" height="48" alt="ruby-jwt" title="ruby-jwt"></a>
  <a href="https://github.com/aws/aws-sdk-ruby"><img src="https://github.com/aws.png?size=64" width="48" height="48" alt="aws-sdk-ruby" title="aws-sdk-ruby"></a>
  <a href="https://github.com/eclipse-paho/paho.mqtt.golang"><img src="https://github.com/eclipse-paho.png?size=64" width="48" height="48" alt="paho.mqtt.golang" title="paho.mqtt.golang"></a>
  <a href="https://github.com/RubyMoney/money-rails"><img src="https://github.com/RubyMoney.png?size=64" width="48" height="48" alt="money-rails" title="money-rails"></a>
  <a href="https://github.com/sustainable-computing-io/kepler"><img src="https://github.com/sustainable-computing-io.png?size=64" width="48" height="48" alt="Kepler" title="Kepler"></a>
  <a href="https://github.com/ONEARMY/community-platform"><img src="https://github.com/ONEARMY.png?size=64" width="48" height="48" alt="community-platform" title="community-platform"></a>
  <a href="https://github.com/rubyforgood/casa"><img src="https://github.com/rubyforgood.png?size=64" width="48" height="48" alt="casa" title="casa"></a>
</p>
<!-- logos:end -->

<!-- contrib:start -->
| # | Project | What it is | Merged PRs | Stars |
|---|---|---|---|---|
| 1 | [grafana](https://github.com/grafana/grafana) | Dashboards for metrics, logs and traces (Go) | [#137887](https://github.com/grafana/grafana/pull/137887) | ![stars](https://img.shields.io/github/stars/grafana/grafana?style=flat-square&logo=github&color=lightgrey) |
| 2 | [rclone](https://github.com/rclone/rclone) | Sync and mount any cloud storage (Go) | [#10171](https://github.com/rclone/rclone/pull/10171) | ![stars](https://img.shields.io/github/stars/rclone/rclone?style=flat-square&logo=github&color=lightgrey) |
| 3 | [tidb](https://github.com/pingcap/tidb) | Distributed SQL database compatible with MySQL (Go) | [#72222](https://github.com/pingcap/tidb/pull/72222) | ![stars](https://img.shields.io/github/stars/pingcap/tidb?style=flat-square&logo=github&color=lightgrey) |
| 4 | [podman](https://github.com/podman-container-tools/podman) | Daemonless tool for running containers and pods (Go) | [#30278](https://github.com/podman-container-tools/podman/pull/30278) | ![stars](https://img.shields.io/github/stars/podman-container-tools/podman?style=flat-square&logo=github&color=lightgrey) |
| 5 | [actual](https://github.com/actualbudget/actual) | Local-first personal budgeting app (TypeScript) | [#9299](https://github.com/actualbudget/actual/pull/9299), [#9608](https://github.com/actualbudget/actual/pull/9608) | ![stars](https://img.shields.io/github/stars/actualbudget/actual?style=flat-square&logo=github&color=lightgrey) |
| 6 | [magic-wormhole](https://github.com/magic-wormhole/magic-wormhole) | Sends files between computers with a short code (Python) | [#777](https://github.com/magic-wormhole/magic-wormhole/pull/777) | ![stars](https://img.shields.io/github/stars/magic-wormhole/magic-wormhole?style=flat-square&logo=github&color=lightgrey) |
| 7 | [cert-manager](https://github.com/cert-manager/cert-manager) | Issues and renews TLS certificates in Kubernetes (Go) | [#9463](https://github.com/cert-manager/cert-manager/pull/9463) | ![stars](https://img.shields.io/github/stars/cert-manager/cert-manager?style=flat-square&logo=github&color=lightgrey) |
| 8 | [rook](https://github.com/rook/rook) | Runs Ceph storage on Kubernetes (Go) | [#18598](https://github.com/rook/rook/pull/18598), [#18727](https://github.com/rook/rook/pull/18727) | ![stars](https://img.shields.io/github/stars/rook/rook?style=flat-square&logo=github&color=lightgrey) |
| 9 | [CopyQ](https://github.com/hluk/CopyQ) | Clipboard manager with history and scripting (C++) | [#3732](https://github.com/hluk/CopyQ/pull/3732), [#3733](https://github.com/hluk/CopyQ/pull/3733), [#3846](https://github.com/hluk/CopyQ/pull/3846) | ![stars](https://img.shields.io/github/stars/hluk/CopyQ?style=flat-square&logo=github&color=lightgrey) |
| 10 | [invoiceninja](https://github.com/invoiceninja/invoiceninja) | Invoicing, quotes and time tracking (PHP) | [#13402](https://github.com/invoiceninja/invoiceninja/pull/13402), [#13629](https://github.com/invoiceninja/invoiceninja/pull/13629), [#13644](https://github.com/invoiceninja/invoiceninja/pull/13644) | ![stars](https://img.shields.io/github/stars/invoiceninja/invoiceninja?style=flat-square&logo=github&color=lightgrey) |
| 11 | [Prometheus Operator](https://github.com/prometheus-operator/prometheus-operator) | Runs Prometheus and Alertmanager on Kubernetes (Go) | [#8896](https://github.com/prometheus-operator/prometheus-operator/pull/8896), [#8897](https://github.com/prometheus-operator/prometheus-operator/pull/8897), [#8898](https://github.com/prometheus-operator/prometheus-operator/pull/8898), [#8904](https://github.com/prometheus-operator/prometheus-operator/pull/8904) | ![stars](https://img.shields.io/github/stars/prometheus-operator/prometheus-operator?style=flat-square&logo=github&color=lightgrey) |
| 12 | [external-dns](https://github.com/kubernetes-sigs/external-dns) | Syncs Kubernetes services to DNS providers (Go) | [#6827](https://github.com/kubernetes-sigs/external-dns/pull/6827), [#7073](https://github.com/kubernetes-sigs/external-dns/pull/7073) | ![stars](https://img.shields.io/github/stars/kubernetes-sigs/external-dns?style=flat-square&logo=github&color=lightgrey) |
| 13 | [tools](https://github.com/golang/tools) | Go's own developer tools and analysis packages, including gopls (Go) | [#760, merged as 9f928a4](https://github.com/golang/tools/commit/9f928a48d5499bc3113eaf6d78bdd2aadc531663) | ![stars](https://img.shields.io/github/stars/golang/tools?style=flat-square&logo=github&color=lightgrey) |
| 14 | [concourse](https://github.com/concourse/concourse) | Container-based CI/CD pipelines (Go) | [#9792](https://github.com/concourse/concourse/pull/9792) | ![stars](https://img.shields.io/github/stars/concourse/concourse?style=flat-square&logo=github&color=lightgrey) |
| 15 | [mockery](https://github.com/vektra/mockery) | Generates mocks from Go interfaces (Go) | [#1207](https://github.com/vektra/mockery/pull/1207) | ![stars](https://img.shields.io/github/stars/vektra/mockery?style=flat-square&logo=github&color=lightgrey) |
| 16 | [agones](https://github.com/agones-dev/agones) | Dedicated Game Server Hosting and Scaling for Multiplayer Games on Kubernetes | [#4922](https://github.com/agones-dev/agones/pull/4922) | ![stars](https://img.shields.io/github/stars/agones-dev/agones?style=flat-square&logo=github&color=lightgrey) |
| 17 | [tortoise-orm](https://github.com/tortoise/tortoise-orm) | Async ORM with relations (Python) | [#2387](https://github.com/tortoise/tortoise-orm/pull/2387) | ![stars](https://img.shields.io/github/stars/tortoise/tortoise-orm?style=flat-square&logo=github&color=lightgrey) |
| 18 | [ruby-jwt](https://github.com/jwt/ruby-jwt) | A ruby implementation of the RFC 7519 OAuth JSON Web Token (JWT) standard. | [#869](https://github.com/jwt/ruby-jwt/pull/869) | ![stars](https://img.shields.io/github/stars/jwt/ruby-jwt?style=flat-square&logo=github&color=lightgrey) |
| 19 | [aws-sdk-ruby](https://github.com/aws/aws-sdk-ruby) | The official AWS SDK for Ruby (Ruby) | [#3544](https://github.com/aws/aws-sdk-ruby/pull/3544) | ![stars](https://img.shields.io/github/stars/aws/aws-sdk-ruby?style=flat-square&logo=github&color=lightgrey) |
| 20 | [paho.mqtt.golang](https://github.com/eclipse-paho/paho.mqtt.golang) | MQTT client that publishes and subscribes through a broker (Go) | [#818](https://github.com/eclipse-paho/paho.mqtt.golang/pull/818) | ![stars](https://img.shields.io/github/stars/eclipse-paho/paho.mqtt.golang?style=flat-square&logo=github&color=lightgrey) |
| 21 | [money-rails](https://github.com/RubyMoney/money-rails) | Money and currency fields for Rails (Ruby) | [#790](https://github.com/RubyMoney/money-rails/pull/790) | ![stars](https://img.shields.io/github/stars/RubyMoney/money-rails?style=flat-square&logo=github&color=lightgrey) |
| 22 | [Kepler](https://github.com/sustainable-computing-io/kepler) | Per-pod energy use as Prometheus metrics (Go) | [#2584](https://github.com/sustainable-computing-io/kepler/pull/2584), [#2591](https://github.com/sustainable-computing-io/kepler/pull/2591), [#2592](https://github.com/sustainable-computing-io/kepler/pull/2592), [#2641](https://github.com/sustainable-computing-io/kepler/pull/2641), [#2709](https://github.com/sustainable-computing-io/kepler/pull/2709) | ![stars](https://img.shields.io/github/stars/sustainable-computing-io/kepler?style=flat-square&logo=github&color=lightgrey) |
| 23 | [community-platform](https://github.com/ONEARMY/community-platform) | Community site for Precious Plastic (TypeScript) | [#4946](https://github.com/ONEARMY/community-platform/pull/4946), [#4950](https://github.com/ONEARMY/community-platform/pull/4950), [#4954](https://github.com/ONEARMY/community-platform/pull/4954), [#5039](https://github.com/ONEARMY/community-platform/pull/5039), [#5071](https://github.com/ONEARMY/community-platform/pull/5071), [#5125](https://github.com/ONEARMY/community-platform/pull/5125), [#5159](https://github.com/ONEARMY/community-platform/pull/5159), [#5161](https://github.com/ONEARMY/community-platform/pull/5161), [#5230](https://github.com/ONEARMY/community-platform/pull/5230), [#5240](https://github.com/ONEARMY/community-platform/pull/5240), [#5250](https://github.com/ONEARMY/community-platform/pull/5250), [#5296](https://github.com/ONEARMY/community-platform/pull/5296), [#5311](https://github.com/ONEARMY/community-platform/pull/5311), [#5316](https://github.com/ONEARMY/community-platform/pull/5316), [#5326](https://github.com/ONEARMY/community-platform/pull/5326) | ![stars](https://img.shields.io/github/stars/ONEARMY/community-platform?style=flat-square&logo=github&color=lightgrey) |
| 24 | [casa](https://github.com/rubyforgood/casa) | Case management for CASA volunteers (Ruby) | [#7319](https://github.com/rubyforgood/casa/pull/7319) | ![stars](https://img.shields.io/github/stars/rubyforgood/casa?style=flat-square&logo=github&color=lightgrey) |
<!-- contrib:end -->

## Achievements

<!-- achievements:start -->
<p align="center">
<a href="https://hub.xerj.org/contributors/A-RYAN-1"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/achievement-xerj-dark.svg">
  <img alt="XERJ Corpus Hub: merged work indexed as reference code for AI coding agents" src="assets/achievement-xerj-light.svg" width="49%">
</picture></a>
<a href="https://blog.joshsoftware.com/2026/12/02/the-water-that-flowed-backwards/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/achievement-josh-dark.svg">
  <img alt="The Water That Flowed Backwards, selected for the Josh Software company blog" src="assets/achievement-josh-light.svg" width="49%">
</picture></a>
</p>
<!-- achievements:end -->

## Writing

<!-- writing:start -->
| # | Post | In one line | Published |
|---|---|---|---|
| 1 | [Claude’s 2x Has a Trap](https://medium.com/@aryan0deshmukh/claudes-2x-has-a-trap-e4707a44bc13) | Double usage until Jan 3, plus one free reset that is worth an hour or most of a week. | 22&nbsp;Dec&nbsp;2026 |
| 2 | [What Claude Code’s Worktree Isolation Actually Isolates](https://medium.com/@aryan0deshmukh/what-claude-codes-worktree-isolation-actually-isolates-b37008a953de) | A lock that lasts as long as the session. | 15&nbsp;Dec&nbsp;2026 |
| 3 | [A Worktree Is Not a Cheaper Clone](https://medium.com/@aryan0deshmukh/a-worktree-is-not-a-cheaper-clone-032c921cd500) | One branch lives in one place. | 1&nbsp;Dec&nbsp;2026 |
| 4 | [size-4 Is Not 16 Pixels](https://medium.com/@aryan0deshmukh/size-4-is-not-16-pixels-58d69e9c15f1) | Byte-identical CSS, yet the icon rendered 20px, not 16px. | 15&nbsp;Nov&nbsp;2026 |
| 5 | [The Line git blame Can’t See](https://medium.com/@aryan0deshmukh/the-line-git-blame-cant-see-b151afd654f1) | git blame has no answer for a line that is already deleted. | 1&nbsp;Nov&nbsp;2026 |
| 6 | [The Fix That Only Reached Half the Server](https://medium.com/@aryan0deshmukh/the-fix-that-only-reached-half-the-server-942aeb0665ac) | One feature recovered; the other stayed down a day and a half. | 15&nbsp;Oct&nbsp;2026 |
| 7 | [The Restart Command That Only Worked When a Human Typed It](https://medium.com/@aryan0deshmukh/the-restart-command-that-only-worked-when-a-human-typed-it-941d30319d22) | The command was right; the shell it ran in was not. | 1&nbsp;Oct&nbsp;2026 |
| 8 | [The Water That Flowed Backwards](https://medium.com/@aryan0deshmukh/the-water-that-flowed-backwards-2a7d6bb04c7c) | One line of Go made water meters report negative use. | 30&nbsp;Sep&nbsp;2026 |
<!-- writing:end -->
