"""Human-readable and JSON report formatters."""

from __future__ import annotations

import json

from pbx_doctor.models import RunReport


def render_text(report: RunReport) -> str:
    lines = [
        f"PBX Doctor {report.tool_version}",
        "=" * 56,
        f"Generated: {report.generated_at}",
        f"Operating system: {report.operating_system}",
        f"Python: {report.python_version}",
        f"Local interface IP: {report.local_ip or 'Not detected'}",
        f"PBX target: {report.target_host or 'Not supplied'}",
        "",
        "CHECK RESULTS",
        "------------",
    ]
    for check in report.checks:
        lines.append(f"[{check.status:<4}] {check.name}: {check.details}")
        if check.recommendation:
            lines.append(f"       Next step: {check.recommendation}")

    statuses = ("PASS", "WARN", "FAIL", "INFO")
    counts = {
        status: sum(check.status == status for check in report.checks)
        for status in statuses
    }
    lines.extend(
        [
            "",
            "SUMMARY",
            "-------",
            " | ".join(f"{status}: {count}" for status, count in counts.items()),
            "",
            "IMPORTANT LIMITATIONS",
            "---------------------",
        ]
    )
    lines.extend(f"- {item}" for item in report.limitations)
    return "\n".join(lines)


def render_markdown(report: RunReport) -> str:
    lines = [
        f"# PBX Doctor report",
        "",
        f"- **Tool version:** {report.tool_version}",
        f"- **Generated (UTC):** {report.generated_at}",
        f"- **Operating system:** {report.operating_system}",
        f"- **Python:** {report.python_version}",
        f"- **Local interface IP:** {report.local_ip or 'Not detected'}",
        f"- **PBX target:** {report.target_host or 'Not supplied'}",
        "",
        "## Checks",
        "",
        "| Status | Check | Details |",
        "|---|---|---|",
    ]
    for check in report.checks:
        details = check.details.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {check.status} | {check.name} | {details} |")
        if check.recommendation:
            lines.extend(["", f"**Next step:** {check.recommendation}", ""])
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report.limitations)
    lines.append("")
    return "\n".join(lines)


def render_json(report: RunReport) -> str:
    return json.dumps(report.to_dict(), indent=2, ensure_ascii=False)
