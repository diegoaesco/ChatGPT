from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional



@dataclass
class ParsedInstruction:
    """Resultado mínimo que necesitamos para crear un evento."""

    summary: str
    start: datetime
    end: datetime


def _extract_duration_minutes(text: str) -> tuple[int, str]:
    """
    Extrae duración en minutos.

    Soporta:
    - "45 minutos"
    - "1 hora"
    - "2 horas"
    Si no encuentra duración, usa 60 minutos por defecto.
    """
    lowered = text.lower()

    minute_match = re.search(r"(\d+)\s*minutos?", lowered)
    if minute_match:
        minutes = int(minute_match.group(1))
        cleaned = re.sub(r"\b\d+\s*minutos?\b", "", text, flags=re.IGNORECASE).strip()
        return minutes, _clean_spaces(cleaned)

    hour_match = re.search(r"(\d+)\s*horas?", lowered)
    if hour_match:
        minutes = int(hour_match.group(1)) * 60
        cleaned = re.sub(r"\b\d+\s*horas?\b", "", text, flags=re.IGNORECASE).strip()
        return minutes, _clean_spaces(cleaned)

    return 60, _clean_spaces(text)


def _extract_day_and_time(text: str, now: Optional[datetime] = None) -> tuple[datetime, str]:
    """
    Extrae fecha/hora de forma simple para una primera versión.

    Formatos soportados (español):
    - "hoy a las 15"
    - "mañana a las 15:30"
    - "pasado mañana a las 09"

    Devuelve la fecha/hora inicial y el texto restante (resumen del evento).
    """
    if now is None:
        now = datetime.now()

    normalized = _clean_spaces(text.lower())

    day_offset = 0
    if normalized.startswith("pasado mañana"):
        day_offset = 2
        rest = normalized[len("pasado mañana") :].strip()
    elif normalized.startswith("mañana"):
        day_offset = 1
        rest = normalized[len("mañana") :].strip()
    elif normalized.startswith("hoy"):
        day_offset = 0
        rest = normalized[len("hoy") :].strip()
    else:
        raise ValueError(
            "No pude interpretar el día. Empieza con 'hoy', 'mañana' o 'pasado mañana'."
        )

    # Permite "a las" o "a la"
    time_match = re.search(r"a\s+la[s]?\s+(\d{1,2})(?::(\d{2}))?", rest)
    if not time_match:
        raise ValueError(
            "No pude interpretar la hora. Usa por ejemplo: 'mañana a las 15 ...'"
        )

    hour = int(time_match.group(1))
    minute = int(time_match.group(2)) if time_match.group(2) else 0

    if hour > 23 or minute > 59:
        raise ValueError("La hora no es válida.")

    target_date = (now + timedelta(days=day_offset)).date()
    start = datetime(
        target_date.year,
        target_date.month,
        target_date.day,
        hour,
        minute,
    )

    # Quitamos la parte de hora para que quede solo el título
    remaining = rest[: time_match.start()] + rest[time_match.end() :]
    remaining = _clean_spaces(remaining)

    return start, remaining


def _clean_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip(" ,.-")


def parse_instruction(text: str, now: Optional[datetime] = None) -> ParsedInstruction:
    """
    Convierte una instrucción en lenguaje natural en datos de evento.

    Ejemplo soportado:
    "mañana a las 15 reunión con Ana 45 minutos"
    """
    if not text or not text.strip():
        raise ValueError("La instrucción está vacía.")

    minutes, without_duration = _extract_duration_minutes(text)
    start, summary = _extract_day_and_time(without_duration, now=now)

    if not summary:
        summary = "Evento sin título"

    end = start + timedelta(minutes=minutes)
    return ParsedInstruction(summary=summary, start=start, end=end)
