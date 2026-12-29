# Architecture

PBX Doctor is intentionally a small command-line application with no runtime dependencies.

## Data flow

1. `cli.py` parses command-line options and validates ports, timeout, and STUN endpoint syntax.
2. `diagnostics.py` runs the requested checks and creates a `RunReport`.
3. `stun.py` implements the minimal RFC 5389 Binding Request/Success Response flow used to retrieve a mapped UDP endpoint.
4. `models.py` defines serializable report data.
5. `report.py` renders the report as terminal text, Markdown, or JSON.

## Design choices

- The tool is read-only with respect to system configuration. It does not alter firewall rules, router settings, DNS settings, or Windows services.
- Network activity is limited to explicitly requested target checks and the configured STUN request. The default STUN endpoint can be disabled.
- The runtime uses only the Python standard library, reducing installation friction and supply-chain exposure.
- Network checks return evidence and recommendations; they do not attempt to make configuration changes automatically.
- STUN parsing validates the response type, magic cookie, transaction ID, attribute length, and address family before returning a mapping.

## Extension points

Potential future modules include DNS SRV lookup, optional SIP OPTIONS/REGISTER probes with explicit user-supplied credentials, RTP loopback testing, and Windows firewall inspection. These should be added only with clear consent, documented network behavior, and tests that distinguish local checks from end-to-end verification.
