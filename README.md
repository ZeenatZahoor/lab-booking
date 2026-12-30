# lab-booking

A small Python module for booking lab equipment by the hour. Two bookings of the same equipment must not overlap.

## Setup

Python 3.14 is needed. Run these commands in the project folder (Windows PowerShell):

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest
```

On Linux and macOS the second command is `source .venv/bin/activate`.

## Checks

```
python -m pytest
ruff check .
mypy
```

All three must pass before a commit. The same three run on GitHub Actions on every push.

## Rules of a booking

- A booking reserves one piece of equipment for one person from a start hour to an end hour, in whole hours.
- The lab is open from 8 to 18. A booking must lie inside these hours.
- The end must be after the start, and a booking is at most 4 hours long.
- Two bookings of the same equipment must not overlap. A booking may start at the hour another one ends.
- Equipment names are compared without looking at capital letters: `Microscope` and `microscope` are the same.
- Wrong input raises `ValueError` with a message that says what was wrong.

## Use

```python
from booking import add_booking, free_hours, make_booking

bookings = add_booking([], make_booking("Microscope", 9, 11, "Ayesha"))
bookings = add_booking(bookings, make_booking("Microscope", 11, 12, "Bilal"))
print(free_hours(bookings, "Microscope"))  # [8, 12, 13, 14, 15, 16, 17]
```
