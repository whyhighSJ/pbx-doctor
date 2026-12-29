# Security policy

## Supported versions

Security fixes are intended for the latest released version. The project is currently in alpha, so users should not rely on it as a security boundary or production monitoring agent.

## Reporting a vulnerability

Please do not report exploitable vulnerabilities in a public issue. Use GitHub's private vulnerability reporting feature for this repository, if enabled, or contact the maintainers privately through the contact details listed in the repository profile.

Include the affected version, impact, reproduction steps, and any suggested mitigation. Do not include real credentials or customer data.

## Security design

PBX Doctor does not store credentials, open a listening service, change system configuration, or transmit diagnostic reports automatically. It does make outbound DNS, TCP, and optional UDP/STUN requests as described in the README. Review the destination and contents of each request before running it on a restricted network.
