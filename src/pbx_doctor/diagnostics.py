"""Network checks used by the command-line application."""

from __future__ import annotations

import platform
import socket
import sys
from collections.abc import Iterable

from pbx_doctor import __version__
from pbx_doctor.models import CheckResult, RunReport
from pbx_doctor.stun import StunError, discover_mapping

LIMITATIONS = [
    (
        "A successful TCP connection confirms reachability to that host and port from "
        "this machine; it does not validate SIP registration or call media."
    ),
    (
        "A STUN result describes the mapping for the temporary UDP socket used by this "
        "check, not the mapping for SIP or RTP ports."
    ),
    (
        "A local UDP bind check only reports whether this computer can bind the selected "
        "port. It does not test router forwarding or inbound Internet reachability."
    ),
    (
        "SIP ALG detection, packet rewriting, firewall policy correctness, and end-to-end "
        "audio require additional packet-level or remote-endpoint tests."
    ),
]


def resolve_host(host: str) -> list[str]:
    """Resolve a host to unique IP addresses."""
    if not host or not host.strip():
        raise ValueError("Host cannot be empty")
    results = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    return sorted({item[4][0] for item in results})


def get_local_ip(target_host: str | None = None) -> str | None:
    """Get the selected outbound interface address without sending application data."""
    probe_host = target_host or "1.1.1.1"
    try:
        infos = socket.getaddrinfo(probe_host, 443, type=socket.SOCK_DGRAM)
        family, socktype, proto, _canonname, sockaddr = infos[0]
        with socket.socket(family, socktype, proto) as sock:
            sock.connect(sockaddr)
            address = sock.getsockname()[0]
            return address if address and address != "0.0.0.0" else None
    except OSError:
        return None


def check_tcp(host: str, port: int, timeout: float) -> CheckResult:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return CheckResult(
                name=f"TCP {host}:{port}",
                status="PASS",
                details="A TCP connection was established successfully.",
            )
    except OSError as exc:
        return CheckResult(
            name=f"TCP {host}:{port}",
            status="WARN",
            details=f"Connection could not be established: {exc}",
            recommendation=(
                "Confirm that the service is listening, the hostname and port are correct, "
                "and outbound/inbound firewall rules allow this connection."
            ),
        )


def check_local_udp_port(port: int) -> CheckResult:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.bind(("0.0.0.0", port))
        return CheckResult(
            name=f"Local UDP bind {port}",
            status="PASS",
            details="The port was available to bind briefly on this computer.",
        )
    except OSError as exc:
        return CheckResult(
            name=f"Local UDP bind {port}",
            status="WARN",
            details=f"The port could not be bound: {exc}",
            recommendation=(
                "Check whether another application is using this port. This check does not "
                "test router port forwarding or remote reachability."
            ),
        )


def run_diagnostics(
    *,
    target_host: str | None,
    tcp_ports: Iterable[int],
    local_udp_ports: Iterable[int],
    stun_server: str | None,
    stun_port: int,
    timeout: float,
) -> RunReport:
    checks: list[CheckResult] = []
    local_ip = get_local_ip(target_host)

    if target_host:
        try:
            addresses = resolve_host(target_host)
            checks.append(
                CheckResult(
                    name=f"DNS {target_host}",
                    status="PASS",
                    details="Resolved to: " + ", ".join(addresses),
                )
            )
            for port in tcp_ports:
                checks.append(check_tcp(target_host, port, timeout))
        except (OSError, ValueError) as exc:
            checks.append(
                CheckResult(
                    name=f"DNS {target_host}",
                    status="FAIL",
                    details=f"Name resolution failed: {exc}",
                    recommendation=(
                        "Check the hostname, DNS server configuration, VPN connection, "
                        "and whether the PBX name is resolvable from this network."
                    ),
                )
            )
    else:
        checks.append(
            CheckResult(
                name="PBX target",
                status="INFO",
                details=(
                    "No PBX hostname was supplied; target-specific DNS and TCP checks "
                    "were skipped."
                ),
                recommendation="Run again with --host your-pbx.example.com to test a PBX endpoint.",
            )
        )

    for port in local_udp_ports:
        checks.append(check_local_udp_port(port))

    if stun_server:
        try:
            mapping, stun_local_ip = discover_mapping(stun_server, stun_port, timeout)
            checks.append(
                CheckResult(
                    name=f"STUN {stun_server}:{stun_port}",
                    status="PASS",
                    details=(
                        f"Temporary UDP socket: {stun_local_ip}; public mapping: "
                        f"{mapping.address}:{mapping.port} ({mapping.attribute})."
                    ),
                    recommendation=(
                        "Compare the local and public mapping as a diagnostic clue only; "
                        "this single test does not classify every NAT behavior."
                    ),
                )
            )
        except (OSError, StunError, ValueError) as exc:
            checks.append(
                CheckResult(
                    name=f"STUN {stun_server}:{stun_port}",
                    status="WARN",
                    details=f"STUN mapping could not be obtained: {exc}",
                    recommendation=(
                        "Confirm UDP access to the selected STUN server, try another trusted "
                        "STUN endpoint, or use --skip-stun if UDP probing is not permitted."
                    ),
                )
            )
    else:
        checks.append(
            CheckResult(
                name="STUN mapping",
                status="INFO",
                details="Skipped by request.",
            )
        )

    return RunReport.create(
        tool_version=__version__,
        operating_system=f"{platform.system()} {platform.release()} ({platform.machine()})",
        python_version=sys.version.split()[0],
        local_ip=local_ip,
        target_host=target_host,
        checks=checks,
        limitations=LIMITATIONS,
    )
