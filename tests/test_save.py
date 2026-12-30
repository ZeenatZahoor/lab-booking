import json
from pathlib import Path

from booking import make_booking, save_bookings


def test_json_text_is_handed_to_the_writer() -> None:
    written: list[tuple[str, str]] = []

    def fake_write(path: str, text: str) -> None:
        written.append((path, text))

    save_bookings([make_booking("Microscope", 9, 11, "Ayesha")], "bookings.json", fake_write)

    assert len(written) == 1
    path, text = written[0]
    assert path == "bookings.json"
    assert json.loads(text) == [
        {"equipment": "Microscope", "start": 9, "end": 11, "booked_by": "Ayesha"}
    ]


def test_no_bookings_gives_an_empty_json_list() -> None:
    written: list[tuple[str, str]] = []

    def fake_write(path: str, text: str) -> None:
        written.append((path, text))

    save_bookings([], "bookings.json", fake_write)

    assert written == [("bookings.json", "[]\n")]


def test_default_writer_writes_a_real_file(tmp_path: Path) -> None:
    path = tmp_path / "bookings.json"
    save_bookings([make_booking("Oscilloscope", 14, 18, "Bilal")], str(path))
    assert json.loads(path.read_text(encoding="utf8"))[0]["equipment"] == "Oscilloscope"
