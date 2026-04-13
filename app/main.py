from __future__ import annotations

import argparse
import os

from dotenv import load_dotenv

from app.calendar_client import create_event, get_calendar_service
from app.parser import parse_instruction


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Crear eventos de Google Calendar desde texto en español."
    )
    parser.add_argument(
        "instruction",
        help="Ejemplo: 'mañana a las 15 reunión con Ana 45 minutos'",
    )

    args = parser.parse_args()

    parsed = parse_instruction(args.instruction)

    timezone = os.getenv("CALENDAR_TIMEZONE", "Europe/Madrid")
    calendar_id = os.getenv("GOOGLE_CALENDAR_ID", "primary")

    service = get_calendar_service()
    created = create_event(
        service=service,
        calendar_id=calendar_id,
        summary=parsed.summary,
        start=parsed.start,
        end=parsed.end,
        timezone=timezone,
    )

    print("Evento creado correctamente")
    print(f"Título: {parsed.summary}")
    print(f"Inicio: {parsed.start}")
    print(f"Fin: {parsed.end}")
    print(f"Enlace: {created.get('htmlLink')}")


if __name__ == "__main__":
    main()
