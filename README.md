![Sergey Romanov — Go, Rust, Python](profile/banner.svg)

Go / Rust / Python engineer. I build developer tools: fast CLIs, observability
plumbing, and local-first tooling for AI agents. I like tools that finish
before the shell prompt returns.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/stats-dark.svg">
  <img width="100%" alt="GitHub contributions, streaks, stars and followers" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/stats-light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/contrib-dark.svg">
  <img width="100%" alt="Daily and weekly contributions over the past year" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/contrib-light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/pulse-dark.svg">
  <img width="100%" alt="Activity over the last 90 days" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/pulse-light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/languages-dark.svg">
  <img width="49%" alt="Language distribution" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/languages-light.svg">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/rhythm-dark.svg">
  <img width="49%" alt="Activity by hour and weekday" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/rhythm-light.svg">
</picture>

## Featured

| Systems & networking | Developer tools |
| --- | --- |
| [**openfd**](https://github.com/saromanov/openfd) · Rust<br>Inspect Linux file descriptors | [**virtudoc**](https://github.com/saromanov/virtudoc) · Python<br>Search local docs from AI agents |
| [**godownload**](https://github.com/saromanov/godownload) · Go<br>Resume parallel transfers | [**rabbitmq-clue**](https://github.com/saromanov/rabbitmq-clue) · Go<br>Inspect queues and replay messages |

### [openfd](https://github.com/saromanov/openfd) — `lsof` that answers instantly

Streams file descriptors straight from `/proc`: socket details from netlink,
deleted files, descriptor leaks, process tree, summary. Single static binary.

```console
$ cargo install openfd        # or: brew install saromanov/tap/openfd
```

![openfd scanning file descriptors and printing a summary](https://raw.githubusercontent.com/saromanov/openfd/HEAD/docs/demo.gif)

### [godownload](https://github.com/saromanov/godownload) — resumable downloads for Go

Library and CLI: multi-segment transfers, checksum verification, rate limiting,
resume, mirror manifests, progress callbacks.

```console
$ go install github.com/saromanov/godownload/cmd/godownload@latest
```

### [virtudoc](https://github.com/saromanov/virtudoc) — offline documentation server for AI agents

SQLite FTS5 index, MCP tools, incremental reindex by content hash. No network,
no API keys. `pip install virtudoc`.

![virtudoc answering a query over the local docs index](https://raw.githubusercontent.com/saromanov/virtudoc/HEAD/demo.gif)

### [rabbitmq-clue](https://github.com/saromanov/rabbitmq-clue) — RabbitMQ operations UI

Dead-letter inspection and replay with publisher confirms, queue-to-queue moves,
topology snapshot and diff, protobuf-aware publish and peek. One binary with an
embedded UI.

## More tools

[dizee](https://github.com/saromanov/dizee) — shrink JSON, logs and diffs before
they hit an agent context window ·
[otelcat](https://github.com/saromanov/otelcat) — `kcat` for OpenTelemetry ·
[logrus-loki-hook](https://github.com/saromanov/logrus-loki-hook) — reliable Loki
hook for logrus and slog ·
[goemits](https://github.com/saromanov/goemits) — Redis Streams event emitter

[All repositories](https://github.com/saromanov?tab=repositories)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/stack-dark.svg">
  <img width="100%" alt="Go, Rust, Python, SQLite, Redis, RabbitMQ, Linux, Git and GitHub Actions" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/stack-light.svg">
</picture>

![Top six primary languages by public repository count, excluding forks](profile/languages.svg)

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/journey-dark.svg">
  <img width="100%" alt="Eight years of GitHub activity" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/journey-light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/board-dark.svg">
  <img width="100%" alt="Latest public events" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/board-light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/skyline-dark.gif">
  <img width="100%" alt="Rotating 3D contribution calendar" src="https://raw.githubusercontent.com/saromanov/saromanov/readme-studio/skyline-light.gif">
</picture>

<p align="center">
  <img src="profile/metrics.svg" alt="GitHub statistics, contributions over the past year and commit streaks">
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/snake-dark.svg">
  <img src="profile/snake.svg" alt="Snake tracing my GitHub contribution calendar">
</picture>

## Contact

[xxsmotur@gmail.com](mailto:xxsmotur@gmail.com)
