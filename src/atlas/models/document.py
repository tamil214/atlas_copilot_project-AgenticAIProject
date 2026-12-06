from dataclasses import dataclass

from atlas.models.exceptions import DomainValidationError


@dataclass
class Document:
    id: str
    title: str
    content: str
    source: str

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise DomainValidationError("Document ID cannot be empty")

        if not self.title.strip():
            raise DomainValidationError("Document title cannot be empty")

        if not self.content.strip():
            raise DomainValidationError("Document content cannot be empty")

        if not self.source.strip():
            raise DomainValidationError("Document source cannot be empty")
