from dataclasses import dataclass
from enum import Enum

from atlas.models.exceptions import DomainValidationError


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class Ticket:
    id: str
    title: str
    description: str
    status: TicketStatus = TicketStatus.OPEN
    priority: TicketPriority = TicketPriority.MEDIUM

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise DomainValidationError("Ticket ID cannot be empty")

        if not self.title.strip():
            raise DomainValidationError("Ticket title cannot be empty")

        if not self.description.strip():
            raise DomainValidationError("Ticket description cannot be empty")
