import pytest

from booking import Booking, add_booking, make_booking, overlaps


def test_make_booking_keeps_the_fields() -> None:
    booking = make_booking("Microscope", 9, 11, "Ayesha")
    assert booking == Booking("Microscope", 9, 11, "Ayesha")


def test_names_are_stripped() -> None:
    booking = make_booking("  Microscope ", 9, 11, " Ayesha ")
    assert booking.equipment == "Microscope"
    assert booking.booked_by == "Ayesha"


@pytest.mark.parametrize(
    ("start", "end"),
    [(8, 9), (17, 18), (8, 12), (14, 18)],
)
def test_bookings_on_the_edges_are_allowed(start: int, end: int) -> None:
    booking = make_booking("Microscope", start, end, "Ayesha")
    assert (booking.start, booking.end) == (start, end)


@pytest.mark.parametrize(
    ("start", "end", "word"),
    [
        (7, 9, "between"),
        (17, 19, "between"),
        (10, 10, "after"),
        (12, 10, "after"),
        (8, 13, "at most"),
    ],
)
def test_wrong_hours_are_rejected(start: int, end: int, word: str) -> None:
    with pytest.raises(ValueError, match=word):
        make_booking("Microscope", start, end, "Ayesha")


def test_empty_equipment_is_rejected() -> None:
    with pytest.raises(ValueError, match="equipment"):
        make_booking("   ", 9, 11, "Ayesha")


def test_empty_person_is_rejected() -> None:
    with pytest.raises(ValueError, match="booked_by"):
        make_booking("Microscope", 9, 11, "")


def test_same_equipment_and_shared_hour_overlap() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("Microscope", 10, 12, "Bilal")
    assert overlaps(first, second)
    assert overlaps(second, first)


def test_booking_may_start_when_another_ends() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("Microscope", 11, 12, "Bilal")
    assert not overlaps(first, second)
    assert not overlaps(second, first)


def test_different_equipment_never_overlaps() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("Oscilloscope", 9, 11, "Bilal")
    assert not overlaps(first, second)


def test_equipment_names_ignore_capital_letters() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("microscope", 10, 12, "Bilal")
    assert overlaps(first, second)


def test_add_booking_returns_a_new_list() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("Microscope", 11, 12, "Bilal")
    before = [first]
    after = add_booking(before, second)
    assert after == [first, second]
    assert before == [first]


def test_add_booking_rejects_an_overlap() -> None:
    first = make_booking("Microscope", 9, 11, "Ayesha")
    second = make_booking("Microscope", 10, 12, "Bilal")
    with pytest.raises(ValueError, match="already booked"):
        add_booking([first], second)
