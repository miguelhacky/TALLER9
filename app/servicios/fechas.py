from datetime import datetime, timedelta, timezone

ZONA_HORARIA_COLOMBIA = timezone(timedelta(hours=-5))


def ahora_colombia() -> datetime:
    return datetime.now(ZONA_HORARIA_COLOMBIA).replace(tzinfo=None)
