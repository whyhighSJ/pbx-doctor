# Limitations and interpretation

PBX Doctor is a first-line preflight helper. It cannot replace a test call, packet capture, PBX-side logs, or a vendor's deployment validation process.

## STUN is not a port-forwarding test

STUN reports the public address/port mapping assigned to the temporary UDP socket created by PBX Doctor. A router can use different mappings for different local ports or destinations. Therefore, a successful STUN check does not confirm that SIP or RTP ports are open, forwarded, or reachable from an external network.

## A TCP connect is not a SIP test

A TCP connection only means that a TCP handshake completed to the selected host and port. It does not validate SIP syntax, TLS certificates, authentication, registration, call setup, or media negotiation. Many SIP deployments use UDP, for which a simple one-way packet send cannot establish that the remote service received or accepted the packet.

## Local UDP bind is not a firewall test

A successful bind means the operating system allowed this process to reserve the port briefly. It says nothing about inbound firewall rules, NAT behavior, router configuration, or remote reachability. A failed bind may simply mean that the intended PBX/SIP process already owns the port.

## SIP ALG and NAT classification

This release does not inspect router configuration, compare SIP payloads across a NAT boundary, or run the full set of NAT behavior discovery tests. Do not use one STUN mapping as a definitive NAT classification or as proof that SIP ALG is enabled or disabled.

## Interpreting a warning

A warning means that a check could not complete. Possible causes include a blocked path, service not listening, DNS filtering, an unavailable STUN server, VPN policy, or a temporary network problem. Verify from both the client network and the PBX/network side before changing production firewall or router settings.
