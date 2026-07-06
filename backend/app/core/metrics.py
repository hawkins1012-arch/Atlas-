"""
In-memory metrics foundation for Atlas.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from time import monotonic


@dataclass
class MetricsSnapshot:
    uptime_seconds: float
    total_requests: int
    requests_by_status_code: dict[str, int]
    average_duration_ms: float


@dataclass
class MetricsRegistry:
    started_at: float = field(default_factory=monotonic)
    total_requests: int = 0
    total_duration_ms: float = 0.0
    requests_by_status_code: dict[str, int] = field(default_factory=dict)

    def record_request(self, status_code: int, duration_ms: float) -> None:
        status_key = str(status_code)

        self.total_requests += 1
        self.total_duration_ms += duration_ms
        self.requests_by_status_code[status_key] = (
            self.requests_by_status_code.get(status_key, 0) + 1
        )

    def snapshot(self) -> MetricsSnapshot:
        average_duration_ms = (
            self.total_duration_ms / self.total_requests
            if self.total_requests > 0
            else 0.0
        )

        return MetricsSnapshot(
            uptime_seconds=round(monotonic() - self.started_at, 2),
            total_requests=self.total_requests,
            requests_by_status_code=dict(self.requests_by_status_code),
            average_duration_ms=round(average_duration_ms, 2),
        )


metrics_registry = MetricsRegistry()