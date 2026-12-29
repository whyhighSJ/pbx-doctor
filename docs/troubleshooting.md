# Troubleshooting guide

## PBX hostname does not resolve

1. Confirm the hostname is typed correctly.
2. Check whether the same hostname resolves on another device on the same network.
3. Confirm the device is using the expected DNS server and VPN profile.
4. If the hostname is private, verify that the client is connected to the network or VPN that hosts the private DNS zone.

## TCP connection fails

1. Confirm the service is configured to listen on the selected TCP port.
2. Verify the correct public/private hostname and port with the PBX administrator.
3. Check outbound firewall policy on the client network and inbound policy on the PBX network.
4. Check whether a VPN, proxy, ISP, or router policy blocks the connection.
5. Test from a second network to separate client-network restrictions from PBX-side restrictions.

A failed TCP test may be expected when the service uses UDP only. Do not treat it as proof that SIP is unavailable.

## STUN request fails

1. Confirm the selected network allows outbound UDP to the STUN server and port.
2. Try another STUN endpoint approved by your organization.
3. Increase `--timeout` for high-latency links.
4. Run with `--skip-stun` if external STUN traffic is not allowed by policy.

## A local UDP port cannot be bound

The port may already be in use. On Windows, inspect active UDP endpoints with:

```powershell
Get-NetUDPEndpoint -LocalPort 5060 | Select-Object LocalAddress, LocalPort, OwningProcess
Get-Process -Id <OwningProcess>
```

Do not stop a service unless you know what owns the port and understand the impact.

## Audio is one-way or missing

PBX Doctor cannot diagnose RTP media paths in this release. Collect the PBX vendor's required RTP port range, test calls in both directions, and review packet captures or PBX-side media logs with the network administrator. Do not infer that RTP is working from a successful STUN result.
