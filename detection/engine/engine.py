"""Deterministic detection: threshold rules over a sliding time window."""

from collections import defaultdict, deque
from collections.abc import Iterable
from datetime import datetime, timedelta
from pathlib import Path
from typing import Literal

import yaml
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

RULES_DIR = Path(__file__).resolve().parents[1] / "rules"


class Event(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    timestamp: AwareDatetime
    fields: dict[str, str]


class Rule(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    id: str
    title: str
    severity: Literal["low", "medium", "high", "critical"]
    mitre_technique: str
    match: dict[str, str] = Field(min_length=1)
    group_by: str
    threshold: int = Field(ge=1)
    window_seconds: int = Field(ge=1)


class Alert(BaseModel):
    model_config = ConfigDict(frozen=True)

    rule_id: str
    title: str
    severity: str
    group: str
    triggered_at: datetime
    event_ids: tuple[str, ...]


def load_rules(directory: Path = RULES_DIR) -> list[Rule]:
    return [
        Rule.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))
        for path in sorted(directory.glob("*.yaml"))
    ]


def evaluate(rule: Rule, events: Iterable[Event]) -> list[Alert]:
    """Return one alert per full window; the window restarts after each alert."""
    window = timedelta(seconds=rule.window_seconds)
    groups: dict[str, deque[Event]] = defaultdict(deque)
    alerts: list[Alert] = []

    for event in sorted(events, key=lambda item: item.timestamp):
        group = event.fields.get(rule.group_by)
        if group is None or any(event.fields.get(k) != v for k, v in rule.match.items()):
            continue
        recent = groups[group]
        recent.append(event)
        while event.timestamp - recent[0].timestamp > window:
            recent.popleft()
        if len(recent) >= rule.threshold:
            alerts.append(
                Alert(
                    rule_id=rule.id,
                    title=rule.title,
                    severity=rule.severity,
                    group=group,
                    triggered_at=event.timestamp,
                    event_ids=tuple(item.id for item in recent),
                )
            )
            recent.clear()
    return alerts
