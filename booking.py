"""Bookings of lab equipment by the hour."""

import json
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path

OPEN_HOUR = 8
CLOSE_HOUR = 18
MAX_HOURS = 4


@dataclass(frozen=True)
class Booking:
    """One piece of equipment reserved for one person from start hour to end hour."""

    equipment: str
    start: int
    end: int
    booked_by: str


def make_booking(equipment: str, start: int, end: int, booked_by: str) -> Booking:
    """Check the input and return a Booking, or raise ValueError."""
    if not equipment.strip():
        raise ValueError("equipment must not be empty")
    if not booked_by.strip():
        raise ValueError("booked_by must not be empty")
    if end <= start:
        raise ValueError(f"end must be after start, got {start} to {end}")
    if start < OPEN_HOUR or end > CLOSE_HOUR:
        raise ValueError(
            f"hours must be between {OPEN_HOUR} and {CLOSE_HOUR}, got {start} to {end}"
        )
    if end - start > MAX_HOURS:
        raise ValueError(f"a booking is at most {MAX_HOURS} hours, got {end - start}")
    return Booking(equipment.strip(), start, end, booked_by.strip())


def overlaps(first: Booking, second: Booking) -> bool:
    """True if both bookings are for the same equipment and share at least one hour."""
    if first.equipment.casefold() != second.equipment.casefold():
        return False
    return first.start < second.end and second.start < first.end


def add_booking(bookings: list[Booking], new: Booking) -> list[Booking]:
    """Return a new list with the booking added, or raise ValueError if it overlaps."""
    for existing in bookings:
        if overlaps(existing, new):
            raise ValueError(
                f"{new.equipment} is already booked from {existing.start} to {existing.end}"
            )
    return [*bookings, new]


def free_hours(bookings: list[Booking], equipment: str) -> list[int]:
    """Return the opening hours in which the equipment is not booked."""
    taken = {
        hour
        for booking in bookings
        if booking.equipment.casefold() == equipment.strip().casefold()
        for hour in range(booking.start, booking.end)
    }
    return [hour for hour in range(OPEN_HOUR, CLOSE_HOUR) if hour not in taken]


def write_file(path: str, text: str) -> None:
    """Write the text to a file on disk."""
    Path(path).write_text(text, encoding="utf8", newline="\n")


def save_bookings(
    bookings: list[Booking],
    path: str,
    write: Callable[[str, str], None] = write_file,
) -> None:
    """Turn the bookings into JSON and hand the text to write."""
    rows = [asdict(booking) for booking in bookings]
    write(path, json.dumps(rows, indent=2) + "\n")
