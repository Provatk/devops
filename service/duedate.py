"""Work out the date by which a mooring permit decision is due."""
from datetime import date, timedelta

DECISION_DAYS = 20  # working days allowed for a decision


def due_date(received: date, holidays=frozenset(), days=DECISION_DAYS) -> date:
    current, left = received, days
    while left > 0:
        current += timedelta(days=1)
        if current.weekday() < 5 and current not in holidays:
            left -= 1
    return current
