from datetime import datetime

from app.parser import parse_instruction


def test_parse_basic_minutes() -> None:
    now = datetime(2026, 4, 13, 10, 0)  # lunes
    parsed = parse_instruction("mañana a las 15 reunión con Ana 45 minutos", now=now)

    assert parsed.summary == "reunión con ana"
    assert parsed.start == datetime(2026, 4, 14, 15, 0)
    assert parsed.end == datetime(2026, 4, 14, 15, 45)


def test_default_duration() -> None:
    now = datetime(2026, 4, 13, 10, 0)
    parsed = parse_instruction("hoy a las 9 planificación semanal", now=now)

    assert parsed.summary == "planificación semanal"
    assert parsed.end == datetime(2026, 4, 13, 10, 0)


def test_hours_duration() -> None:
    now = datetime(2026, 4, 13, 10, 0)
    parsed = parse_instruction("pasado mañana a las 16 demo cliente 2 horas", now=now)

    assert parsed.summary == "demo cliente"
    assert parsed.start == datetime(2026, 4, 15, 16, 0)
    assert parsed.end == datetime(2026, 4, 15, 18, 0)
