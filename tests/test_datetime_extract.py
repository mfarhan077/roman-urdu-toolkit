from datetime import date, time

from roman_urdu import extract_date, extract_datetime, extract_time

TODAY = date(2026, 12, 26)


def test_relative_days():
    assert extract_date("aaj appointment chahiye", today=TODAY) == date(2026, 12, 26)
    assert extract_date("kal 3 baje", today=TODAY) == date(2026, 12, 27)
    assert extract_date("parson subah", today=TODAY) == date(2026, 12, 28)
    assert extract_date("agle hafte", today=TODAY) == date(2027, 1, 2)


def test_explicit_dates():
    assert extract_date("30 december ko", today=TODAY) == date(2026, 12, 30)
    assert extract_date("5 january ko", today=TODAY) == date(2027, 1, 5)
    assert extract_date("30/12 ko", today=TODAY) == date(2026, 12, 30)


def test_no_date():
    assert extract_date("appointment chahiye", today=TODAY) is None


def test_clock_times():
    assert extract_time("3 baje") == time(3, 0)
    assert extract_time("teen baje") == time(3, 0)
    assert extract_time("shaam 7 baje") == time(19, 0)
    assert extract_time("subah 9 baje") == time(9, 0)
    assert extract_time("raat 8 baje") == time(20, 0)
    assert extract_time("dopahar 1 baje") == time(13, 0)
    assert extract_time("3:30 baje") == time(3, 30)


def test_fractional_hours():
    assert extract_time("saade teen baje") == time(3, 30)
    assert extract_time("sawa teen baje") == time(3, 15)
    assert extract_time("paune teen baje") == time(2, 45)
    assert extract_time("dhai baje") == time(2, 30)
    assert extract_time("shaam saade saat baje") == time(19, 30)


def test_part_of_day_defaults():
    assert extract_time("kal subah") == time(9, 0)
    assert extract_time("aaj shaam") == time(17, 0)
    assert extract_time("appointment chahiye") is None


def test_extract_datetime():
    result = extract_datetime("kal shaam 7 baje appointment chahiye", today=TODAY)
    assert result is not None
    assert result.date() == date(2026, 12, 27)
    assert result.time() == time(19, 0)
    assert extract_datetime("shukriya", today=TODAY) is None
