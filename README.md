# Jarede Silva

Systems and backend engineer with 20+ years shipping production software — building native database drivers and tooling in **Blood** and **Rust**, multi-harness **AI coding-agent** workflows, and enterprise integration platforms.

## Now (Dec 2026)

- **Native Oracle driver for Blood** — building [`blood-odpi`](https://github.com/jarede/blood-odpi) (ODPI-C + thin C11 shim) with session pooling, full Oracle type coverage, effect-based telemetry, offline fake-ODPI-C tests, and reproducible benchmarks.
- **Blood compiler & stdlib QA** — active community contributor to [`anomalyco/blood`](https://github.com/anomalyco/blood) with 30+ minimal reproductions and open compiler diagnostics/caching issues ([`#11892`](https://github.com/anomalyco/blood/issues/11892), [`#13414`](https://github.com/anomalyco/blood/issues/13414)).
- **AI agent harnesses** — maintaining [`jstack`](https://github.com/jarede/jstack), a portable suite of skills, playbooks, multi-model routing, and formal-verification workflows (`TLA+` / `Lean 4`) for Claude Code, OpenCode, and Antigravity.
- **Minimalist Rust tooling** — shipping cross-platform CLIs ([`dev-cli`](https://github.com/jarede/dev-cli)) and low-level terminal UIs ([`mini-tui`](https://github.com/jarede/mini-tui)).

## Selected Open-Source Work

| Project | What it is | Highlights |
|---|---|---|
| **[`blood-odpi`](https://github.com/jarede/blood-odpi)** | Native Oracle client for the [Blood](https://github.com/anomalyco/blood) language via ODPI-C | **1.29× faster** wall time, **3.42× less CPU**, **2.65× less peak memory**, and **557 KB binary** vs. 32 MB `python-oracledb` thick venv; effect-based `OracleObserver`, offline test suite |
| **[`mini-tui`](https://github.com/jarede/mini-tui)** | Minimal POSIX terminal UI in Rust | **1 dependency (`libc`)**, raw mode, scrollback redraw, Vim normal mode, `/run` SGR sidebar, **~1.7 ms** startup, **71 PTY screen-comparison tests** + fuzzer |
| **[`jstack`](https://github.com/jarede/jstack)** | Agent skills, playbooks & multi-model harness | **30+ skills**, **24 principles**, **23 playbooks**, Orca plugin, multi-model review panels, and `TLA+`/`Lean 4` statechart checks for Claude Code, OpenCode & Antigravity |
| **[`dev-cli`](https://github.com/jarede/dev-cli)** | Cross-platform Rust (`edition 2024`) ops & dev CLI | Automated macOS/Linux/Windows releases, self-hosted Homebrew tap & Scoop bucket, live Docker log TUI/web portal, AI token/cost stats, and multi-host `panorama` snapshots |

## Capabilities & Active Stack

Each axis is a tool-agnostic engineering capability; the outer marker shows the primary stack driving it today, and inner markers track active expansion in Rust and Blood.

![Hand-drawn-style engineering capabilities radar as of Dec 2026 with six axes: Backend and APIs (Python outer, Rust advancing), Systems integration (Python outer, Rust advancing), DevOps and CI/CD (Docker), Databases and Oracle (Oracle/SQL outer, Blood advancing), Systems and native (Rust outer, Blood close behind), and AI agent engineering (Agents/MCP).](assets/skills-progress-full.svg)

## Current Stack

- **Systems & Native:** Rust (`edition 2024`, Axum, Tokio, Clap, `libc`, Rune), Blood (`FFI`, C11 shims, Objective-C bridges), ODPI-C
- **Backend & Data:** Python 3.14 (FastAPI, Polars, Pydantic, `oracledb`, `uv`, `ruff`, `ty`, `pytest`), Apache Airflow 3, Oracle SQL / PL-SQL, SQLite
- **AI Engineering:** Claude Code, OpenCode, Antigravity, MCP (including native Blood stdio shims), multi-model fleet orchestration, `AGENTS.md` / `CLAUDE.md`
- **Ops & Delivery:** Docker / Compose, GitLab CI, GitHub Actions (cross-platform builds & automated Homebrew/Scoop releases), structured observability (`tracing`, `loguru`)

## Enterprise & Track Record

- **20+ years in production engineering** (since 2004), combining hands-on architecture with technical leadership across **70+ delivered projects**.
- **Retail, supply chain & ERP integration** — commercial/pricing middleware, replenishment & demand forecasting, distribution center dashboards, e-commerce marketplace connectors, POS & electronic shelf label automation, and self-service SQL reporting platforms, with systems from **2015, 2016, and 2019 still running in production today**.

<details>
<summary>Full career timeline (2004–2026)</summary>

- **2004** — Java desktop automation and commercial Swing applications
- **2006** — Web services in Python
- **2011** — Joined GitHub
- **2013** — Demand-forecasting and replenishment system for retail stores and distribution centers
- **2014** — Adopted Docker and self-hosted GitLab CE
- **2015** — Distribution-center BI reporting platform and public supplier delivery-scheduling portal (BPM/workflow) — *still in production*
- **2016** — ERP ↔ e-commerce marketplace order integration — *still in production*
- **2017** — Supervised linear-regression forecasting rolled out across all stores and warehouses
- **2019** — Commercial, pricing, and logistics middleware bridging ERP, supply chain, and store-floor systems — *still in production*
- **2020** — Started writing Rust
- **2026 (Apr)** — Daily AI coding-agent workflows (Claude Code, OpenCode, Copilot CLI) and custom cost/token analytics
- **2026 (Jul–Sep)** — Shipped cross-platform Rust CLI ([`dev-cli`](https://github.com/jarede/dev-cli)) and POSIX single-dep TUI ([`mini-tui`](https://github.com/jarede/mini-tui))
- **2026 (Nov)** — Published [`jstack`](https://github.com/jarede/jstack) multi-harness agent skills and orchestration suite
- **2026 (Dec)** — Published [`blood-odpi`](https://github.com/jarede/blood-odpi) native Oracle driver for Blood, native MCP/macOS/Android experiments, and 30+ compiler/stdlib repros upstream in [`anomalyco/blood`](https://github.com/anomalyco/blood)

</details>
