from dataclasses import dataclass

from atlas.models.exceptions import DomainValidationError


@dataclass
class Answer:
    id: str
    ticket_id: str
    content: str
    source_document_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise DomainValidationError("Answer ID cannot be empty")

        if not self.ticket_id.strip():
            raise DomainValidationError("Ticket ID cannot be empty")

        if not self.content.strip():
            raise DomainValidationError("Answer content cannot be empty")

        for document_id in self.source_document_ids:
            if not document_id.strip():
                raise DomainValidationError("Source document ID cannot be empty")
