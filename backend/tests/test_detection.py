from datetime import UTC, datetime, timedelta

from detection.engine import Event, evaluate, load_rules

START = datetime(2026, 1, 1, tzinfo=UTC)
RULE = next(rule for rule in load_rules() if rule.id == "SOC-AUTH-001")


def login(number: int, seconds: int, ip: str = "203.0.113.7", outcome: str = "failure") -> Event:
    return Event(
        id=f"e{number}",
        timestamp=START + timedelta(seconds=seconds),
        fields={"event_type": "authentication", "outcome": outcome, "source_ip": ip},
    )


def test_threshold_inside_window_raises_one_alert_with_its_evidence() -> None:
    alerts = evaluate(RULE, [login(i, i * 10) for i in range(5)])
    assert len(alerts) == 1
    assert alerts[0].group == "203.0.113.7"
    assert alerts[0].event_ids == ("e0", "e1", "e2", "e3", "e4")


def test_slow_failures_do_not_alert() -> None:
    assert evaluate(RULE, [login(i, i * 30) for i in range(10)]) == []


def test_sources_are_counted_separately() -> None:
    assert evaluate(RULE, [login(i, i, ip=f"203.0.113.{i % 2}") for i in range(8)]) == []


def test_successful_logins_are_ignored() -> None:
    assert evaluate(RULE, [login(i, i, outcome="success") for i in range(10)]) == []
