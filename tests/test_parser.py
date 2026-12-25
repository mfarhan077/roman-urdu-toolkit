from datetime import date

from roman_urdu import parse_message

TODAY = date(2026, 12, 26)


def test_full_booking_message():
    result = parse_message(
        "Assalam o Alaikum, kal shaam 7 bajay appointment chaiye", today=TODAY
    )
    assert result.intent == "booking"
    assert result.datetime is not None
    assert result.datetime.date() == date(2026, 12, 27)
    assert result.datetime.hour == 19
    assert result.numbers == [7]


def test_cancellation_message():
    result = parse_message("meri kal wali appointment cancel kar dein", today=TODAY)
    assert result.intent == "cancellation"
    assert result.date == date(2026, 12, 27)


def test_price_message():
    result = parse_message("fees kitnay hain?", today=TODAY)
    assert result.intent == "price_inquiry"
    assert result.datetime is None


def test_to_dict_is_json_friendly():
    data = parse_message("parson subah 9 baje", today=TODAY).to_dict()
    assert data["datetime"] == "2026-12-28T09:00:00"
    assert data["normalized"] == "parson subah 9 baje"
