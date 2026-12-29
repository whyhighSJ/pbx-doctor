# PBX Doctor

**A privacy-friendly network preflight checker for VoIP and PBX deployments.**

PBX Doctor helps administrators collect useful first-line diagnostics when a softphone, desk phone, or PBX cannot connect reliably. It runs on Windows, Linux, and macOS and uses only the Python standard library at runtime.

> **Project status: Alpha (0.1.0).** This is an initial, useful diagnostic tool - not a replacement for a full SIP/RTP test suite, packet capture, or a vendor's firewall checker.

## The problem

VoIP support investigations often begin with a vague report such as "the phone cannot register" or "audio does not work." Before investigating credentials or PBX configuration, administrators need basic evidence: does the PBX name resolve, can the client reach a configured TCP service, is a local UDP port already occupied, and what public mapping does a temporary UDP socket receive?

PBX Doctor gathers those signals into one readable report without installing a background service or collecting telemetry.

## What it checks

- **DNS resolution:** resolves the PBX hostname supplied with `--host`.
- **TCP reachability:** optionally attempts TCP connections to one or more ports on the PBX host.
- **Local UDP bind availability:** optionally checks whether a selected UDP port can be bound briefly on the local computer.
- **STUN mapping:** sends an RFC 5389 Binding Request to a configurable STUN server and reports the public address/port mapping for that temporary socket.
- **Reports:** prints a terminal report, emits JSON, and can save a Markdown report.

## What it does not claim to check

- A successful TCP connection does not prove that SIP registration, authentication, or voice media works.
- A STUN response does not prove that SIP port 5060, TLS port 5061, or an RTP port range is forwarded correctly. The STUN request uses its own temporary UDP socket.
- Binding a UDP port locally does not test the router, NAT, Windows Firewall inbound rules, or Internet reachability.
- The current release does not reliably detect SIP ALG rewriting, classify all NAT types, or validate two-way RTP audio.

See [Limitations](docs/limitations.md) before using the results to change firewall or router settings.

## Requirements

- Python 3.10 or later (CI checks Python 3.10 and 3.14)
- Windows 10/11, Linux, or macOS
- Network access for the checks you choose to run
- No third-party runtime packages

## Installation

### Install from a source checkout

```powershell
# Windows PowerShell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
pbx-doctor --help
```

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
pbx-doctor --help
```

For development and tests:

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

You can also run it without installing the console command:

```bash
python -m pbx_doctor --help
```

## Quick start

### 1. Check a PBX hostname and SIP TLS TCP port

```bash
pbx-doctor --host pbx.example.com --tcp-port 5061
```

### 2. Check more than one TCP port

```bash
pbx-doctor --host pbx.example.com --tcp-port 443 --tcp-port 5061
```

TCP ports are not assumed: test only the services that your PBX administrator says should be reachable.

### 3. Check whether a local UDP port is available to bind

```bash
pbx-doctor --local-udp-port 5060
```

If another application already owns the port, the bind check reports a warning. This is not automatically a fault - a local SIP service may be expected to own that port.

### 4. Save a Markdown report

```bash
pbx-doctor --host pbx.example.com --tcp-port 5061 --output reports/network-check.md
```

### 5. Produce JSON for another tool

```bash
pbx-doctor --host pbx.example.com --tcp-port 5061 --json
```

### 6. Use a different STUN server or skip STUN

```bash
pbx-doctor --stun-server stun.example.net:3478
pbx-doctor --skip-stun --host pbx.example.com --tcp-port 5061
```

Only use a STUN service you trust. The STUN server sees the source public IP address and UDP source port of the request.

## Command reference

| Argument | Description | Default |
|---|---|---|
| `--host HOST` | PBX hostname or IP to resolve and test | Not set |
| `--tcp-port PORT` | TCP port to test on `--host`; repeatable | No TCP test |
| `--local-udp-port PORT` | Try to bind a local UDP port; repeatable | No local bind test |
| `--stun-server HOST:PORT` | STUN server endpoint | `stun.l.google.com:19302` |
| `--skip-stun` | Do not contact a STUN server | Off |
| `--timeout SECONDS` | Timeout per network operation | `3.0` |
| `--json` | Print JSON instead of the terminal report | Off |
| `--output PATH` | Save a Markdown report | Not set |
| `-h`, `--help` | Show help | - |

For IPv6 STUN server addresses, use brackets: `--stun-server [2001:db8::1]:3478`.

## Understanding the result

- **PASS:** the specific operation succeeded.
- **WARN:** the operation did not complete, but the result alone is not proof of a product fault.
- **FAIL:** a required operation in this run failed, such as resolving the supplied PBX hostname.
- **INFO:** a check was skipped or a target-specific check was not requested.

The process exits with code `1` when a check is marked `FAIL`, `0` when there are no failures, and `2` when a report cannot be written. Warnings do not cause a non-zero exit code.

## Privacy and security

- No telemetry, analytics, cloud account, or background service is included.
- The tool does not read PBX credentials, browser data, call recordings, or contact lists.
- DNS resolution sends the supplied hostname to the configured system resolver.
- STUN sends a UDP Binding Request to the selected STUN endpoint. The endpoint observes your public source IP and source port.
- TCP checks initiate a connection to the hostname and ports you explicitly supply.
- Reports can contain hostnames, local IP addresses, public IP addresses, and network error details. Review and sanitize reports before posting them publicly.

Read [SECURITY.md](SECURITY.md) before reporting a security issue.

## Troubleshooting

See [docs/troubleshooting.md](docs/troubleshooting.md) for practical interpretation and next steps.

## Development

The architecture and module boundaries are described in [docs/architecture.md](docs/architecture.md). The project uses `pytest` for tests and `ruff` for linting. GitHub Actions currently verifies Python 3.10 and 3.14 on Windows and Linux. macOS remains a supported target; its hosted runner checks are temporarily paused because GitHub reports that the available macOS runners are busy.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue for larger changes, and include tests and documentation updates with code changes.

## License

MIT - see [LICENSE](LICENSE).

## Windows downloads

The first Windows x64 build includes a Setup installer, a portable executable, a ZIP bundle, and SHA-256 checksums. Download them from the [v0.1.0 GitHub Release](https://github.com/whyhighSJ/pbx-doctor/releases/tag/v0.1.0). Follow the [Windows installation guide](docs/windows-installation.md).

These are unsigned Windows binaries. See the installation guide for the security notice. Linux and macOS executables are not included in this first release.

## Releases

Download versioned source snapshots and binary releases from [GitHub Releases](https://github.com/whyhighSJ/pbx-doctor/releases).
