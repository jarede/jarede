# Jarede Silva

Systems and backend engineer shipping production software since 2004. I build native database and directory drivers in **[Blood](https://github.com/anomalyco/blood)**, minimalist tooling in **Rust**, multi-harness **AI coding-agent** workflows, and the data and integration platforms behind retail, supply-chain, and ERP operations.

## Selected Open-Source Work

Two native drivers for Blood built on one pattern: a thin typed Blood surface over an audited C library, loaded dynamically at runtime, observed without leaking data, and tested offline.

```mermaid
flowchart LR
    App["Blood application"]
    ODPI["blood-odpi<br/>Blood API + thin C11 shim"]
    ODPIC["ODPI-C"]
    IC["Oracle Instant Client<br/>libclntsh"]
    ORA[("Oracle Database")]
    LDAP["blood-ldap<br/>Blood API"]
    LIBLDAP["OpenLDAP libldap<br/>dlopen · runtime loaded"]
    DIR[("LDAPv3 directory")]

    App --> ODPI --> ODPIC --> IC --> ORA
    App --> LDAP --> LIBLDAP --> DIR
```

### [`blood-odpi`](https://github.com/jarede/blood-odpi) — native Oracle driver for Blood

Unofficial native Oracle database driver for Blood, built on [ODPI-C](https://oracle.github.io/odpi/) and a thin C11 shim.

- **Wire protocol delegated, not reimplemented.** TNS framing, authentication, TLS 1.3 / mTLS, and Native Network Encryption stay in Oracle Instant Client (`libclntsh`), loaded dynamically at runtime through ODPI-C with no build-time Oracle headers.
- **Built for real application workloads.** Session pooling with health checks and session instrumentation; named and positional binds; bulk array DML with batch errors and row counts; PL/SQL `OUT` / `IN OUT` parameters and `SYS_REFCURSOR`; Oracle collections (`SYS.ODCINUMBERLIST`, `SYS.ODCIVARCHAR2LIST`); resizable `CLOB` / `NCLOB` / `BLOB`; and exact `NUMBER`, `DATE`, `TIMESTAMP`, and `INTERVAL` handling.
- **Observable without leaking data.** Effect-based `OracleObserver` emits structured operation events with no SQL, bind values, or credentials, paired with a `SqlDb` adapter layer and bounded cursor streaming.
- **Offline tests, reproducible benchmarks.** An offline fake-ODPI-C suite exercises the driver with no database. Reproducible benchmarks against the `python-oracledb` thick client on Oracle 19c ATP (1-way TLS) show ~1.3× faster wall time, ~3.4× less CPU, and ~2.6× less peak memory in a sub-megabyte native binary vs. a ~32 MB Python environment; methodology and current numbers stay in the repository.

### [`blood-ldap`](https://github.com/jarede/blood-ldap) — native LDAPv3 client for Blood

Unofficial native LDAPv3 client backed by [OpenLDAP](https://www.openldap.org/) (`libldap`), Apache-2.0 licensed.

- **TLS stays in audited hands.** LDAPv3 wire framing, BER decoding, TLS / StartTLS, and certificate verification are delegated to distro-maintained `libldap` rather than a pre-alpha pure-Blood TLS stack.
- **Zero build-time headers.** `libldap` is loaded dynamically at runtime via `dlopen` (`libldap.so.2` on Linux, `libldap.dylib` on macOS).
- **Security-first defaults.** An RFC 4513 safeguard rejects empty bind DNs and empty passwords before `ldap_sasl_bind_s`, filter values are escaped (`escape_filter_value`), and TLS verification modes are explicit.
- **Safe telemetry and offline tests.** Effect-based `LdapObserver` emits structured operation events without DNs, passwords, filters, URIs, or error messages, backed by an offline test suite.

Other public tooling lives in [all repositories](https://github.com/jarede?tab=repositories).

## Capabilities & Stack

Four tool-agnostic domains and the representative stack behind each — no arbitrary proficiency scales, no version pins. Generated from [`assets/render_capability_map.py`](assets/render_capability_map.py).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/capability-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/capability-map-light.svg">
  <img src="assets/capability-map-light.svg" width="830" alt="Capability stack across four durable domains. 01 Systems and Native FFI (Drivers, CLIs, terminal tooling; blood-odpi, blood-ldap, Rust CLIs): Blood (FFI, C11 shims, dlopen), Rust (CLIs, async, POSIX TUI), C11, ODPI-C, OpenLDAP libldap. 02 Backend and Data Engineering (Services, pipelines, SQL reporting; retail, supply-chain and ERP platforms): Python (FastAPI, Polars, Pydantic, oracledb), uv / ruff / pytest, Apache Airflow, Oracle SQL / PL-SQL, SQLite. 03 AI Agent Engineering (Multi-harness agent workflows; skills, playbooks and routing): Claude Code, OpenCode, Antigravity, MCP (incl. native stdio shims), Structured skills and playbooks, Multi-model orchestration. 04 Delivery and Operations (Builds, releases, observability; cross-platform releases and logs): Docker / Compose, GitLab CI, GitHub Actions (cross-platform releases), Structured observability.">
</picture>

## Engineering Defaults

- **Delegate protocol and crypto risk** to audited C libraries (`libclntsh`, `libldap`) while keeping the language layer thin, typed, and inspectable.
- **Resolve native dependencies at runtime** via ODPI-C and `dlopen`, avoiding vendor build headers and keeping binary footprints small.
- **Make telemetry safe by construction** with effect-based observers that never carry SQL, binds, credentials, DNs, filters, or URIs.
- **Test the full driver path offline** using fake native boundaries so CI needs no live database or directory server.

## Track Record

Production engineering since 2004, combining hands-on architecture with technical leadership across dozens of delivered systems in retail, supply chain, and ERP integration: commercial and pricing middleware, replenishment and demand forecasting, distribution-center analytics, e-commerce marketplace connectors, POS and electronic shelf-label automation, and self-service SQL reporting platforms. Core systems built in 2015, 2016, and 2019 remain in production.

<details>
<summary><strong>Career timeline</strong></summary>

- **2004** — Java desktop automation and commercial Swing applications
- **2006** — Web services in Python
- **2011** — Joined GitHub
- **2013** — Demand-forecasting and replenishment system for retail stores and distribution centers
- **2014** — Adopted Docker and self-hosted GitLab CE
- **2015** — Distribution-center BI reporting platform and public supplier delivery-scheduling portal *(still in production)*
- **2016** — ERP ↔ e-commerce marketplace order integration *(still in production)*
- **2017** — Supervised linear-regression forecasting across stores and warehouses
- **2019** — Commercial, pricing, and logistics middleware bridging ERP, supply chain, and store-floor systems *(still in production)*
- **2020** — Started writing Rust
- **2026** — Native FFI libraries and upstream compiler/stdlib bug reports in [Blood](https://github.com/anomalyco/blood); cross-platform Rust CLI and POSIX terminal tooling; daily multi-harness AI coding-agent workflows

</details>
