from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import Enum

from atlas.models.exceptions import DomainValidationError


class AgentRunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class AgentRun:
    id: str
    ticket_id: str
    status: AgentRunStatus = AgentRunStatus.PENDING
    started_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    completed_at: datetime | None = None

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise DomainValidationError("Agent run ID cannot be empty")

        if not self.ticket_id.strip():
            raise DomainValidationError("Ticket ID cannot be empty")

        if self.started_at.tzinfo is None or self.started_at.utcoffset() is None:
            raise DomainValidationError("Started-at timestamp must be timezone-aware")

        if self.completed_at is not None:
            if (
                self.completed_at.tzinfo is None
                or self.completed_at.utcoffset() is None
            ):
                raise DomainValidationError(
                    "Completed-at timestamp must be timezone-aware"
                )

            if self.completed_at < self.started_at:
                raise DomainValidationError(
                    "Completed-at timestamp cannot be earlier than started-at"
                )
