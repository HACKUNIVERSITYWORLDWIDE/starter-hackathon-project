"""Incident domain model.

Two project rules live here:
* every incident has its own ID and an append-only history;
* AI output is never stored as a verified fact. A finding becomes verified only
  when a named analyst confirms it.
"""

from datetime import UTC, datetime
from enum import StrEnum
from typing import Self
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, model_validator


def utc_now() -> datetime:
    return datetime.now(UTC)


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class IncidentStatus(StrEnum):
    OPEN = "open"
    INVESTIGATING = "investigating"
    CONTAINED = "contained"
    CLOSED = "closed"


class ActorType(StrEnum):
    ANALYST = "analyst"
    SYSTEM = "system"
    AI = "ai"


class FindingSource(StrEnum):
    ANALYST = "analyst"
    DETECTION = "detection"
    AI = "ai"


class Actor(BaseModel):
    model_config = ConfigDict(frozen=True)

    type: ActorType
    name: str = Field(min_length=1)


class HistoryEntry(BaseModel):
    model_config = ConfigDict(frozen=True)

    timestamp: datetime = Field(default_factory=utc_now)
    actor: Actor
    action: str
    rationale: str = ""


class Finding(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(default_factory=lambda: f"FND-{uuid4().hex[:12]}")
    statement: str = Field(min_length=1)
    source: FindingSource
    verified: bool = False
    verified_by: Actor | None = None

    @model_validator(mode="after")
    def verification_needs_an_analyst(self) -> Self:
        by_analyst = self.verified_by is not None and self.verified_by.type is ActorType.ANALYST
        if self.verified != by_analyst:
            raise ValueError("a finding is verified only when an analyst confirms it")
        return self


class Incident(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    title: str = Field(min_length=1)
    severity: Severity
    status: IncidentStatus = IncidentStatus.OPEN
    created_at: datetime = Field(default_factory=utc_now)
    findings: tuple[Finding, ...] = ()
    history: tuple[HistoryEntry, ...] = ()
