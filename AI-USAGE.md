# AI usage

An AI coding assistant (Claude Code) was used in this project to write the code and the tests and to run the checks.

## What AI generated

- `booking.py`: the `Booking` dataclass and the functions `make_booking`, `overlaps`, `add_booking`, `free_hours`, `write_file` and `save_bookings`.
- The tests in `tests/test_booking.py` and `tests/test_save.py`.
- `pyproject.toml`, `.gitignore`, `.gitattributes`, the CI workflow and the README.

## What I checked or changed

- `pytest`, `ruff check .` and `mypy` (strict) were run before every commit that has code.
- The tests for `make_booking`, and for `overlaps` and `add_booking`, were committed while they still failed, before the code; `git log` shows the order.
- The refactoring commit changes only `booking.py`; the tests were green before and after it and were not touched.
- The setup steps in the README were followed on a fresh clone of the repository, and all three checks passed there.
- `requirements.txt` was checked to be plain text with one pinned version on every line.

## What I rejected

- A `Booking` class with methods `overlaps` and `add`: the rules are small, so a frozen dataclass and plain functions are enough and easier to test.
- Changing the list inside `add_booking`: it returns a new list, so a failed booking can never leave the caller's list half changed.
- Hours with minutes (`datetime`): whole hours are enough for the need and keep the boundary cases clear.
- Treating a booking that starts when another ends as an overlap: the equipment is free again at that hour.
