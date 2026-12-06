from datetime import UTC, datetime, timedelta

import pytest

from atlas.models import (
    AgentRun,
    AgentRunStatus,
    Answer,
    Document,
    DomainValidationError,
    Ticket,
    TicketPriority,
    TicketStatus,
)


def test_ticket_creation_with_defaults() -> None:
    ticket = Ticket(
        id="TICKET-001",
        title="Login issue",
        description="User cannot log in",
    )

    assert ticket.id == "TICKET-001"
    assert ticket.title == "Login issue"
    assert ticket.description == "User cannot log in"
    assert ticket.status == TicketStatus.OPEN
    assert ticket.priority == TicketPriority.MEDIUM


def test_ticket_creation_with_custom_values() -> None:
    ticket = Ticket(
        id="TICKET-002",
        title="Payment issue",
        description="Payment failed",
        status=TicketStatus.IN_PROGRESS,
        priority=TicketPriority.HIGH,
    )

    assert ticket.status == TicketStatus.IN_PROGRESS
    assert ticket.priority == TicketPriority.HIGH


def test_ticket_rejects_empty_id() -> None:
    with pytest.raises(DomainValidationError):
        Ticket(
            id=" ",
            title="Login issue",
            description="User cannot log in",
        )


def test_ticket_rejects_empty_title() -> None:
    with pytest.raises(DomainValidationError):
        Ticket(
            id="TICKET-003",
            title=" ",
            description="User cannot log in",
        )


def test_ticket_rejects_empty_description() -> None:
    with pytest.raises(DomainValidationError):
        Ticket(
            id="TICKET-004",
            title="Login issue",
            description=" ",
        )


def test_document_creation() -> None:
    document = Document(
        id="DOC-001",
        title="Login Guide",
        content="Steps to resolve login issues",
        source="Knowledge Base",
    )

    assert document.id == "DOC-001"
    assert document.title == "Login Guide"
    assert document.content == "Steps to resolve login issues"
    assert document.source == "Knowledge Base"


def test_document_rejects_empty_id() -> None:
    with pytest.raises(DomainValidationError):
        Document(
            id=" ",
            title="Login Guide",
            content="Steps to resolve login issues",
            source="Knowledge Base",
        )


def test_document_rejects_empty_title() -> None:
    with pytest.raises(DomainValidationError):
        Document(
            id="DOC-002",
            title=" ",
            content="Steps to resolve login issues",
            source="Knowledge Base",
        )


def test_document_rejects_empty_content() -> None:
    with pytest.raises(DomainValidationError):
        Document(
            id="DOC-003",
            title="Login Guide",
            content=" ",
            source="Knowledge Base",
        )


def test_document_rejects_empty_source() -> None:
    with pytest.raises(DomainValidationError):
        Document(
            id="DOC-004",
            title="Login Guide",
            content="Steps to resolve login issues",
            source=" ",
        )


def test_answer_creation() -> None:
    answer = Answer(
        id="ANS-001",
        ticket_id="TICKET-001",
        content="Try resetting your password.",
        source_document_ids=("DOC-001", "DOC-002"),
    )

    assert answer.id == "ANS-001"
    assert answer.ticket_id == "TICKET-001"
    assert answer.content == "Try resetting your password."
    assert answer.source_document_ids == ("DOC-001", "DOC-002")


def test_answer_creation_without_source_documents() -> None:
    answer = Answer(
        id="ANS-002",
        ticket_id="TICKET-002",
        content="Please contact support.",
    )

    assert answer.source_document_ids == ()


def test_answer_rejects_empty_id() -> None:
    with pytest.raises(DomainValidationError):
        Answer(
            id=" ",
            ticket_id="TICKET-001",
            content="Answer content",
        )


def test_answer_rejects_empty_ticket_id() -> None:
    with pytest.raises(DomainValidationError):
        Answer(
            id="ANS-003",
            ticket_id=" ",
            content="Answer content",
        )


def test_answer_rejects_empty_content() -> None:
    with pytest.raises(DomainValidationError):
        Answer(
            id="ANS-004",
            ticket_id="TICKET-001",
            content=" ",
        )


def test_answer_rejects_empty_source_document_id() -> None:
    with pytest.raises(DomainValidationError):
        Answer(
            id="ANS-005",
            ticket_id="TICKET-001",
            content="Answer content",
            source_document_ids=("DOC-001", " "),
        )


def test_agent_run_creation_with_defaults() -> None:
    run = AgentRun(
        id="RUN-001",
        ticket_id="TICKET-001",
    )

    assert run.id == "RUN-001"
    assert run.ticket_id == "TICKET-001"
    assert run.status == AgentRunStatus.PENDING
    assert run.started_at.tzinfo is not None
    assert run.completed_at is None


def test_agent_run_creation_with_completion_time() -> None:
    started_at = datetime(2026, 12, 6, 10, 0, tzinfo=UTC)
    completed_at = started_at + timedelta(minutes=5)

    run = AgentRun(
        id="RUN-002",
        ticket_id="TICKET-002",
        status=AgentRunStatus.COMPLETED,
        started_at=started_at,
        completed_at=completed_at,
    )

    assert run.status == AgentRunStatus.COMPLETED
    assert run.completed_at == completed_at


def test_agent_run_rejects_empty_id() -> None:
    with pytest.raises(DomainValidationError):
        AgentRun(
            id=" ",
            ticket_id="TICKET-001",
        )


def test_agent_run_rejects_empty_ticket_id() -> None:
    with pytest.raises(DomainValidationError):
        AgentRun(
            id="RUN-003",
            ticket_id=" ",
        )


def test_agent_run_rejects_naive_started_at() -> None:
    with pytest.raises(DomainValidationError):
        AgentRun(
            id="RUN-004",
            ticket_id="TICKET-001",
            started_at=datetime(2026, 12, 6, 10, 0),
        )


def test_agent_run_rejects_naive_completed_at() -> None:
    started_at = datetime(2026, 12, 6, 10, 0, tzinfo=UTC)

    with pytest.raises(DomainValidationError):
        AgentRun(
            id="RUN-005",
            ticket_id="TICKET-001",
            started_at=started_at,
            completed_at=datetime(2026, 12, 6, 10, 5),
        )


def test_agent_run_rejects_completion_before_start() -> None:
    started_at = datetime(2026, 12, 6, 10, 0, tzinfo=UTC)
    completed_at = started_at - timedelta(minutes=5)

    with pytest.raises(DomainValidationError):
        AgentRun(
            id="RUN-006",
            ticket_id="TICKET-001",
            started_at=started_at,
            completed_at=completed_at,
        )
