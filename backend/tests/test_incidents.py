import pytest
from pydantic import ValidationError

from app.models.incident import (
    Actor,
    ActorType,
    Finding,
    FindingSource,
    IncidentStatus,
    Severity,
)
from app.services.incident_service import (
    FindingNotFoundError,
    IncidentNotFoundError,
    IncidentService,
)

ANALYST = Actor(type=ActorType.ANALYST, name="analyst-1")
AI = Actor(type=ActorType.AI, name="gemma")


@pytest.fixture
def service() -> IncidentService:
    return IncidentService()


def test_each_incident_gets_its_own_id_and_history(service: IncidentService) -> None:
    first = service.create("Phishing", Severity.HIGH, ANALYST)
    second = service.create("Malware", Severity.LOW, ANALYST)
    assert first.id != second.id
    assert [entry.action for entry in first.history] == ["incident.created"]
    assert service.list() == (first, second)


def test_status_change_records_the_decision(service: IncidentService) -> None:
    incident = service.create("Phishing", Severity.HIGH, ANALYST)
    updated = service.change_status(
        incident.id, IncidentStatus.CONTAINED, ANALYST, "Mailbox isolated"
    )
    assert updated.status is IncidentStatus.CONTAINED
    assert updated.history[0] == incident.history[0]
    assert updated.history[-1].rationale == "Mailbox isolated"
    assert updated.history[-1].actor == ANALYST


def test_status_change_needs_a_rationale(service: IncidentService) -> None:
    incident = service.create("Phishing", Severity.HIGH, ANALYST)
    with pytest.raises(ValueError):
        service.change_status(incident.id, IncidentStatus.CLOSED, ANALYST, " ")
    assert service.get(incident.id) == incident


def test_ai_finding_stays_unverified_until_an_analyst_confirms(service: IncidentService) -> None:
    incident = service.create("Phishing", Severity.HIGH, ANALYST)
    incident = service.add_finding(incident.id, "Likely credential theft", FindingSource.AI, AI)
    finding = incident.findings[0]
    assert not finding.verified

    with pytest.raises(PermissionError):
        service.verify_finding(incident.id, finding.id, AI, "I am sure")

    verified = service.verify_finding(incident.id, finding.id, ANALYST, "Matches proxy logs")
    assert verified.findings[0].verified
    assert verified.findings[0].source is FindingSource.AI
    assert verified.findings[0].verified_by == ANALYST


def test_model_rejects_verification_without_an_analyst() -> None:
    with pytest.raises(ValidationError):
        Finding(statement="x", source=FindingSource.AI, verified=True)
    with pytest.raises(ValidationError):
        Finding(statement="x", source=FindingSource.AI, verified=True, verified_by=AI)


def test_unknown_ids_are_reported(service: IncidentService) -> None:
    with pytest.raises(IncidentNotFoundError):
        service.get("INC-0")
    incident = service.create("Phishing", Severity.HIGH, ANALYST)
    with pytest.raises(FindingNotFoundError):
        service.verify_finding(incident.id, "FND-0", ANALYST, "reason")
