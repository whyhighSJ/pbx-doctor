"""Shared data models used by diagnostics and report renderers."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Literal

Status = Literal["PASS", "WARN", "FAIL", "INFO"]


@dataclass(slots=True)
class CheckResult:
    name: str
    status: Status
    details: str
    recommendation: str | None = None

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(slots=True)
class RunReport:
    tool_version: str
    generated_at: str
    operating_system: str
    python_version: str
    local_ip: str | None
    target_host: str | None
    checks: list[CheckResult]
    limitations: list[str]

    @classmethod
    def create(
        cls,
        *,
        tool_version: str,
        operating_system: str,
        python_version: str,
        local_ip: str | None,
        target_host: str | None,
        checks: list[CheckResult],
        limitations: list[str],
    ) -> "RunReport":
        return cls(
            tool_version=tool_version,
            generated_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
            operating_system=operating_system,
            python_version=python_version,
            local_ip=local_ip,
            target_host=target_host,
            checks=checks,
            limitations=limitations,
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "tool_version": self.tool_version,
            "generated_at": self.generated_at,
            "operating_system": self.operating_system,
            "python_version": self.python_version,
            "local_ip": self.local_ip,
            "target_host": self.target_host,
            "checks": [check.to_dict() for check in self.checks],
            "limitations": self.limitations,
        }
