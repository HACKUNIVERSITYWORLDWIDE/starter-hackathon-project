"""Incident engine foundation: every change also writes a history entry.

Storage is in memory for now, so data is lost on restart.
"""

import logging
from threading import Lock
from typing import Any

from app.models.incident import (
    Actor,
    ActorType,
    Finding,
    FindingSource,
    HistoryEntry,
    Incident,
    IncidentStatus,
    Severity,
    utc_now,
)

logger = logging.getLogger(__name__)


class IncidentNotFoundError(LookupError):
    pass


class FindingNotFoundError(LookupError):
    pass


class IncidentService:
    def __init__(self) -> None:
        self._incidents: dict[str, Incident] = {}
        self._lock = Lock()

    def create(self, title: str, severity: Severity, actor: Actor) -> Incident:
        with self._lock:
            created_at = utc_now()
            incident = Incident(
                id=f"INC-{created_at.year}-{len(self._incidents) + 1:05d}",
                title=title,
                severity=severity,
                created_at=created_at,
            )
            return self._save(incident, actor, "incident.created")

    def get(self, incident_id: str) -> Incident:
        try:
            return self._incidents[incident_id]
        except KeyError:
            raise IncidentNotFoundError(incident_id) from None

    def list(self) -> tuple[Incident, ...]:
        with self._lock:
            return tuple(self._incidents.values())

    def change_status(
        self, incident_id: str, status: IncidentStatus, actor: Actor, rationale: str
    ) -> Incident:
        if not rationale.strip():
            raise ValueError("a status change needs a rationale")
        with self._lock:
            incident = self.get(incident_id)
            action = f"status.changed:{incident.status}->{status}"
            return self._save(incident, actor, action, rationale, status=status)

    def add_finding(
        self, incident_id: str, statement: str, source: FindingSource, actor: Actor
    ) -> Incident:
        """Add an unverified finding, whatever its source."""
        with self._lock:
            incident = self.get(incident_id)
            finding = Finding(statement=statement, source=source)
            return self._save(
                incident,
                actor,
                f"finding.added:{finding.id}",
                findings=(*incident.findings, finding),
            )

    def verify_finding(
        self, incident_id: str, finding_id: str, analyst: Actor, rationale: str
    ) -> Incident:
        if analyst.type is not ActorType.ANALYST:
            raise PermissionError("only an analyst can verify a finding")
        if not rationale.strip():
            raise ValueError("verification needs a rationale")
        with self._lock:
            incident = self.get(incident_id)
            if all(finding.id != finding_id for finding in incident.findings):
                raise FindingNotFoundError(finding_id)
            findings = tuple(
                finding.model_copy(update={"verified": True, "verified_by": analyst})
                if finding.id == finding_id
                else finding
                for finding in incident.findings
            )
            return self._save(
                incident, analyst, f"finding.verified:{finding_id}", rationale, findings=findings
            )

    def _save(
        self, incident: Incident, actor: Actor, action: str, rationale: str = "", **changes: Any
    ) -> Incident:
        entry = HistoryEntry(actor=actor, action=action, rationale=rationale)
        updated = incident.model_copy(update={**changes, "history": (*incident.history, entry)})
        self._incidents[updated.id] = updated
        logger.info("incident=%s actor_type=%s action=%s", updated.id, actor.type, action)
        return updated
