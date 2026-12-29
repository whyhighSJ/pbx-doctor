# PBX Doctor

**Privacy-friendly network preflight checks for VoIP and PBX deployments.**

PBX Doctor is an early-stage command-line diagnostic tool for Windows, Linux and macOS. It gathers first-line network evidence when a softphone, desk phone or PBX cannot connect reliably.

> **Status: Alpha / 0.1.0.** This is not a replacement for packet capture, a SIP/RTP test suite or a vendor firewall checker.

## Features

- Resolve a PBX hostname through the system DNS resolver.
- Test explicitly selected TCP services.
- Check whether a local UDP port can be bound.
- Query an RFC 5389 STUN server and report the mapped address for a temporary UDP socket.
- Generate terminal, JSON and Markdown reports.
- Run without third-party runtime dependencies, telemetry or a background service.

## Source code and full documentation

The complete project source tree is provided in **[pbx-doctor-source.tar.gz](pbx-doctor-source.tar.gz)**. It contains the Python package, automated tests, GitHub Actions workflow, requirements, architecture and troubleshooting guides, MIT license, contribution rules, security policy, issue templates and release documentation.

Extract the archive and enter the `pbx-doctor/` directory to work with the project.

## Requirements

- Python 3.10 or newer.
- Windows 10/11, Linux or macOS.
- Network access for the selected checks.

## Install from source

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
pbx-doctor --help
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
pbx-doctor --help
```

## Quick start

```bash
pbx-doctor --host pbx.example.com --tcp-port 5061
pbx-doctor --host pbx.example.com --tcp-port 443 --tcp-port 5061 --json
pbx-doctor --local-udp-port 5060 --skip-stun
```

## Important limitations

A successful TCP connection does not prove SIP registration or audio works. A STUN result describes the mapping of the temporary UDP socket used for that request; it does **not** prove that SIP or RTP ports are forwarded. A local UDP bind test does not verify inbound firewall policy, NAT or router forwarding. PBX Doctor does not currently detect SIP ALG rewriting or validate two-way RTP media.

Review `docs/limitations.md` and `docs/troubleshooting.md` in the source archive before changing firewall or router settings.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

The project includes a GitHub Actions workflow configured for Windows, Linux and macOS across Python 3.10-3.14. The 16 automated tests passed in the original development environment; GitHub Actions must run after publication to verify the hosted matrix.

## License

MIT. The full license text is included in the source archive.
