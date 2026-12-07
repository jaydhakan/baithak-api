from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from app.domain.time import day_start_ms, to_ms, week_range_ms

IST = ZoneInfo("Asia/Kolkata")


def test_week_range_is_the_iso_week_from_monday_midnight_in_the_timezone() -> None:
    # Sunday 2026-12-06 23:30 IST is still the week of Monday 2026-11-30.
    sunday_night = to_ms(datetime(2026, 12, 6, 23, 30, tzinfo=IST))
    assert week_range_ms(sunday_night, IST) == (
        day_start_ms(date(2026, 11, 30), IST),
        day_start_ms(date(2026, 12, 7), IST),
    )


def test_week_range_starts_at_its_own_monday_midnight() -> None:
    monday = day_start_ms(date(2026, 12, 7), IST)
    start, end = week_range_ms(monday, IST)
    assert start == monday
    assert end - start == timedelta(days=7) / timedelta(milliseconds=1)


def test_week_range_follows_the_timezone_not_utc() -> None:
    # 2026-12-06 20:00 UTC is Monday 01:30 in IST: the next week there.
    late_sunday_utc = to_ms(datetime(2026, 12, 6, 20, 0, tzinfo=ZoneInfo("UTC")))
    assert week_range_ms(late_sunday_utc, IST)[0] == day_start_ms(date(2026, 12, 7), IST)
