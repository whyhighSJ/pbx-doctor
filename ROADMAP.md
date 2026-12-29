# Roadmap

This roadmap is a set of possible next steps, not a promise that every item will be implemented.

## Near term

- Add deterministic integration tests using a local mock STUN server.
- Improve Windows network adapter and default gateway reporting.
- Add optional DNS SRV lookups for SIP service discovery.
- Add a report redaction option for hostnames and IP addresses.

## Later, with careful security review

- Optional SIP OPTIONS probe for explicitly selected endpoints.
- Optional RTP loopback test requiring a second endpoint under the user's control.
- More complete NAT behavior discovery when the selected STUN server supports RFC 5780.
- Signed standalone Windows executable releases.

Features that send credentials, register SIP accounts, listen on network ports, or modify operating-system/router configuration require explicit opt-in, dedicated documentation, and security review before implementation.
