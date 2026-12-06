class AtlasError(Exception):
    """Base exception for all Atlas Copilot domain errors."""


class DomainValidationError(AtlasError):
    """Raised when domain model validation fails."""


class ResourceNotFoundError(AtlasError):
    """Raised when a requested resource cannot be found."""


class ResourceConflictError(AtlasError):
    """Raised when a resource conflicts with an existing resource."""
