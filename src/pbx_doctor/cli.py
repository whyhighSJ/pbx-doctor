"""Command-line interface for PBX Doctor."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pbx_doctor.diagnostics import run_diagnostics
from pbx_doctor.report import render_json, render_markdown, render_text


def _parse_port(value: str) -> int:
    try:
        port = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Port must be an integer") from exc
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("Port must be between 1 and 65535")
    return port


def _parse_host_port(value: str) -> tuple[str, int]:
    # Bracketed IPv6 addresses are supported: [2001:db8::1]:3478
    if value.startswith("["):
        closing = value.find("]")
        if closing < 0 or value[closing + 1 : closing + 2] != ":":
            raise argparse.ArgumentTypeError("IPv6 STUN address must look like [address]:port")
        host, port_text = value[1:closing], value[closing + 2 :]
    else:
        if ":" not in value:
            raise argparse.ArgumentTypeError("STUN server must be in host:port format")
        host, port_text = value.rsplit(":", 1)
    if not host:
        raise argparse.ArgumentTypeError("STUN hostname cannot be empty")
    try:
        port = _parse_port(port_text)
    except argparse.ArgumentTypeError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc
    return host, port


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pbx-doctor",
        description="Run practical network preflight checks for a VoIP/PBX endpoint.",
        epilog=(
            "Example: pbx-doctor --host pbx.example.com --tcp-port 5061 "
            "--local-udp-port 5060 --output pbx-network-report.md"
        ),
    )
    parser.add_argument("--host", help="PBX hostname or IP address to check")
    parser.add_argument(
        "--tcp-port",
        type=_parse_port,
        action="append",
        default=[],
        help="TCP port to test on --host; may be repeated (example: --tcp-port 5061)",
    )
    parser.add_argument(
        "--local-udp-port",
        type=_parse_port,
        action="append",
        default=[],
        help="Check whether a UDP port can be bound locally; may be repeated",
    )
    parser.add_argument(
        "--stun-server",
        default="stun.l.google.com:19302",
        help="STUN endpoint in host:port format (default: stun.l.google.com:19302)",
    )
    parser.add_argument("--skip-stun", action="store_true", help="Skip the external STUN request")
    parser.add_argument(
        "--timeout", type=float, default=3.0, help="Network timeout in seconds (default: 3)"
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    parser.add_argument("--output", type=Path, help="Also save a Markdown report to this path")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    stun_host: str | None = None
    stun_port = 19302
    if not args.skip_stun:
        try:
            stun_host, stun_port = _parse_host_port(args.stun_server)
        except argparse.ArgumentTypeError as exc:
            parser.error(str(exc))

    report = run_diagnostics(
        target_host=args.host,
        tcp_ports=args.tcp_port,
        local_udp_ports=args.local_udp_port,
        stun_server=stun_host,
        stun_port=stun_port,
        timeout=args.timeout,
    )

    markdown = render_markdown(report)
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(markdown, encoding="utf-8")
        except OSError as exc:
            print(f"Could not write report to {args.output}: {exc}", file=sys.stderr)
            return 2

    print(render_json(report) if args.json else render_text(report))
    if args.output and not args.json:
        print(f"\nMarkdown report saved to: {args.output}")

    return 1 if any(check.status == "FAIL" for check in report.checks) else 0


if __name__ == "__main__":
    raise SystemExit(main())
