# Product requirements

## Goal

Provide a small, safe, repeatable first-line network diagnostic utility for administrators investigating VoIP/PBX connectivity.

## Intended users

- Helpdesk and technical support teams.
- Small-business IT administrators.
- PBX installers and network technicians.

## Functional requirements

1. The application must run on Windows, Linux, and macOS with Python 3.10 or newer.
2. The application must accept an optional PBX hostname or IP address.
3. When a PBX target is supplied, the application must resolve it and report the resulting addresses or a clear DNS failure.
4. The application must support zero or more user-selected TCP port checks against that target.
5. The application must support zero or more local UDP bind availability checks.
6. The application must support an optional RFC 5389 STUN Binding Request against a configurable host and port.
7. The application must support skipping STUN.
8. The application must produce terminal text and JSON output, and optionally save a Markdown report.
9. Network operations must use finite timeouts and return actionable error details.
10. The application must return process exit codes suitable for scripting.

## Non-functional requirements

- No runtime third-party dependencies.
- No telemetry, background service, credential collection, or automatic system configuration changes.
- Clear disclosure of outbound network traffic and report privacy considerations.
- Unit tests must not depend on a live PBX or public STUN service.
- CI must run tests across Windows, Linux, and macOS. The current workflow checks Python 3.10 and 3.14 on each operating system and replaces obsolete runs on the same branch.
- The project must publish setup, usage, architecture, troubleshooting, security, contributing, and limitation documentation.

## Acceptance criteria for version 0.1.0

- [x] CLI accepts PBX hostname, repeated TCP ports, repeated local UDP ports, STUN endpoint, timeout, JSON, and Markdown output options.
- [x] DNS, TCP, local UDP bind, and STUN checks produce structured results.
- [x] STUN response parser validates the transaction and mapped address.
- [x] Reports document limitations and privacy considerations.
- [x] Automated tests cover argument validation, report formats, STUN parsing, and a local STUN round trip.
- [x] GitHub issue/PR templates and CI workflow are included.
- [ ] Windows/Linux/macOS matrix passes in GitHub Actions after repository publication.
- [ ] A release is built and tagged by a maintainer.

The cross-platform CI matrix still needs a successful GitHub Actions run, and a maintainer must create and verify a tagged release.
