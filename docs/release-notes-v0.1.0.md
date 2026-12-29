# PBX Doctor v0.1.0 - Alpha

First public alpha release of PBX Doctor, a privacy-friendly command-line preflight checker for VoIP and PBX network troubleshooting.

## Windows downloads

- **Recommended:** `PBXDoctor-Setup-0.1.0-Windows-x64.exe` - standard Windows installer with Start Menu shortcuts.
- **Portable executable:** `PBXDoctor.exe` - run from Command Prompt or PowerShell.
- **Portable bundle:** `PBXDoctor-Windows-x64.zip` - executable plus README, license, changelog, and documentation.
- **Integrity:** `SHA256SUMS.txt` - SHA-256 checksums for the downloaded files.

Download these files from the Assets section below. See [Windows installation](https://github.com/whyhighSJ/pbx-doctor/blob/main/docs/windows-installation.md) for step-by-step instructions.

The Windows binaries are not code-signed in this first release. SmartScreen or antivirus may display a warning. Download only from this official release and verify SHA-256 checksums. Do not disable security protections.

## Included

- DNS resolution for a supplied PBX hostname.
- Configurable TCP reachability checks.
- Local UDP bind availability checks.
- RFC 5389 STUN Binding Request and mapped-address parsing.
- Terminal, JSON, and Markdown diagnostic reports.
- No third-party runtime dependencies, telemetry, or background service.
- Product requirements, architecture, troubleshooting, limitations, security, contribution, and release documentation.

## Verification

- 16 automated tests pass.
- GitHub Actions passed on Ubuntu and Windows using Python 3.10 and Python 3.14.
- Package installation, test execution, and Ruff lint checks passed in all four CI jobs.

## Not yet verified

- macOS GitHub Actions coverage is not included in this release's successful CI matrix. The source is designed to support macOS, but this release does not claim a passing macOS CI run.
- Native Linux and macOS executables are not included in this release.

## Important limitations

- A successful TCP connection does not prove SIP registration, authentication, or call audio.
- A STUN result describes the temporary UDP socket's public mapping. It does not prove that SIP or RTP ports are forwarded.
- A local UDP bind check does not test inbound firewall policy, NAT, or router forwarding.
- SIP ALG detection and two-way RTP media validation are not implemented in this version.

See the README and `docs/limitations.md` before using diagnostic results to change production network settings.

## Installation

Windows: run the Setup executable from the Assets section. Python is not required for the bundled Windows executable. See the Windows installation guide for more details.
