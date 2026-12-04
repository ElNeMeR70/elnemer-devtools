# ⚡ elnemer-devtools (`elnemer-dev` Unified CLI)

> **32 Zero-Dependency Everyday Developer Utilities in One Command** — Codegen, JWT/DotEnv/Dockerfile/K8s Security Linters, SQL Index Advisor, AST Dead-Code Scanner, cURL/HAR Translators, and LLM Token Cost Guard.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Live Browser Studio](https://img.shields.io/badge/Live%20Web%20Tools-tools.elnemer--ai.com%2Fdev-0284c7)](https://tools.elnemer-ai.com/dev/)

## Quick Install | التثبيت السريع
```bash
git clone https://github.com/ElNeMeR70/elnemer-devtools.git
cd elnemer-devtools
pip install -e .

# List all 32 built-in subcommands:
elnemer-dev list

# Examples:
elnemer-dev json-schema-codegen '{"id": 1, "name": "Nemer"}' --target typescript
elnemer-dev sql-index-advisor "SELECT * FROM orders WHERE user_id = 7 ORDER BY created_at DESC"
elnemer-dev uuidv7-ulid-codec -n 5
elnemer-dev dockerfile-slim-linter ./Dockerfile
```

## 🌐 Try Online in Browser (Zero Install)
Use the interactive browser version directly at: **[https://tools.elnemer-ai.com/dev/](https://tools.elnemer-ai.com/dev/)**

## 📦 Included Subcommands (32 Tools)
| Subcommand | CLI Help |
| :--- | :--- |
| `cidr-subnet-architect` | `elnemer-dev cidr-subnet-architect --help` |
| `circuit-breaker-retry` | `elnemer-dev circuit-breaker-retry --help` |
| `conventional-changelog-gen` | `elnemer-dev conventional-changelog-gen --help` |
| `cron-schedule-simulator` | `elnemer-dev cron-schedule-simulator --help` |
| `csv-data-profiler` | `elnemer-dev csv-data-profiler --help` |
| `dead-code-ast-scanner` | `elnemer-dev dead-code-ast-scanner --help` |
| `dockerfile-slim-linter` | `elnemer-dev dockerfile-slim-linter --help` |
| `env-schema-doctor` | `elnemer-dev env-schema-doctor --help` |
| `git-secret-precommit` | `elnemer-dev git-secret-precommit --help` |
| `graphql-complexity-guard` | `elnemer-dev graphql-complexity-guard --help` |
| `har-to-curl-codegen` | `elnemer-dev har-to-curl-codegen --help` |
| `http-retry-curl-explainer` | `elnemer-dev http-retry-curl-explainer --help` |
| `json-schema-codegen` | `elnemer-dev json-schema-codegen --help` |
| `jwt-security-inspector` | `elnemer-dev jwt-security-inspector --help` |
| `k8s-manifest-validator` | `elnemer-dev k8s-manifest-validator --help` |
| `llm-token-cost-guard` | `elnemer-dev llm-token-cost-guard --help` |
| `markdown-link-doctor` | `elnemer-dev markdown-link-doctor --help` |
| `monorepo-dag-runner` | `elnemer-dev monorepo-dag-runner --help` |
| `ndjson-log-profiler` | `elnemer-dev ndjson-log-profiler --help` |
| `openapi-mock-generator` | `elnemer-dev openapi-mock-generator --help` |
| `rate-limiter-algorithms` | `elnemer-dev rate-limiter-algorithms --help` |
| `redos-regex-auditor` | `elnemer-dev redos-regex-auditor --help` |
| `security-headers-grader` | `elnemer-dev security-headers-grader --help` |
| `semver-conflict-resolver` | `elnemer-dev semver-conflict-resolver --help` |
| `sql-index-advisor` | `elnemer-dev sql-index-advisor --help` |
| `sql-to-sqlalchemy-dataclass` | `elnemer-dev sql-to-sqlalchemy-dataclass --help` |
| `sqlite-schema-migrator` | `elnemer-dev sqlite-schema-migrator --help` |
| `tls-cert-expiry-auditor` | `elnemer-dev tls-cert-expiry-auditor --help` |
| `unified-diff-stats` | `elnemer-dev unified-diff-stats --help` |
| `uuidv7-ulid-codec` | `elnemer-dev uuidv7-ulid-codec --help` |
| `webhook-hmac-verifier` | `elnemer-dev webhook-hmac-verifier --help` |
| `yaml-toml-json-bridge` | `elnemer-dev yaml-toml-json-bridge --help` |

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — Founder & Chief AI Architect at [ElNeMeR AI Solutions](https://elnemer-ai.com)
