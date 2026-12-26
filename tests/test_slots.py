from datetime import date, datetime, time, timezone
from zoneinfo import ZoneInfo

import clinics.slots
from clinics.slots import Clinic, available_slots, day_slots

DUHOK = Clinic("DUH-1", "Afia Duhok", "Asia/Baghdad", time(8, 0), time(12, 0))
COXS_BAZAR = Clinic("CXB-2", "Afia Camp 2", "Asia/Dhaka", time(9, 0), time(13, 0))

MONDAY = date(2026, 11, 16)
FRIDAY = date(2026, 11, 20)


def test_first_slot_is_opening_time():
    slots = day_slots(DUHOK, MONDAY)
    assert slots[0].hour == 8 and slots[0].minute == 0


def test_slots_are_20_minutes_apart():
    slots = day_slots(DUHOK, MONDAY)
    assert (slots[1] - slots[0]).seconds == 20 * 60


def test_closed_on_friday():
    assert day_slots(DUHOK, FRIDAY) == []


def test_booked_slot_is_not_available():
    first = day_slots(DUHOK, MONDAY)[0]
    early_morning = datetime(2026, 11, 16, 6, 0)  # 06:00 local, before opening
    free = available_slots(DUHOK, MONDAY, booked={first}, now=early_morning)
    assert first not in free


# ---------------------------------------------------------------
# YOUR TESTS: add your three unusual inputs below.
# Example ideas: count the slots in one morning, a clinic in
# Bangladesh, or calling available_slots without `now`.
# Run with:  python -m pytest tests/test_slots.py -v
# ---------------------------------------------------------------


def test_last_slot_ends_by_closing_time_1600():
    clinic = Clinic("T-1", "Test 16:00", "Asia/Baghdad", time(8, 0), time(16, 0))
    last = day_slots(clinic, MONDAY)[-1]
    assert (last.hour, last.minute) == (15, 40)


def test_last_slot_ends_by_closing_time_1210():
    clinic = Clinic("T-2", "Test 12:10", "Asia/Baghdad", time(8, 0), time(12, 10))
    last = day_slots(clinic, MONDAY)[-1]
    assert (last.hour, last.minute) == (11, 40)


def test_naive_now_exactly_on_a_slot_is_not_offered():
    now = datetime(2026, 11, 16, 11, 0)  # 11:00 clinic time, no time zone
    first = available_slots(DUHOK, MONDAY, booked=set(), now=now)[0]
    assert (first.hour, first.minute) == (11, 20)


def test_utc_now_compares_real_moments_in_bangladesh():
    now = datetime(2026, 11, 16, 5, 0, tzinfo=timezone.utc)  # 11:00 in Dhaka
    first = available_slots(COXS_BAZAR, MONDAY, booked=set(), now=now)[0]
    assert (first.hour, first.minute) == (11, 20)


FIXED_MOMENT = datetime(2026, 11, 16, 5, 0, tzinfo=timezone.utc)  # 11:00 in Dhaka


class FakeClock(datetime):
    """datetime whose now() is frozen; naive now() acts like a server set to UTC."""

    @classmethod
    def now(cls, tz=None):
        if tz is None:
            return FIXED_MOMENT.replace(tzinfo=None)
        return FIXED_MOMENT.astimezone(tz)


def test_without_now_uses_clinic_clock(monkeypatch):
    monkeypatch.setattr(clinics.slots, "datetime", FakeClock)
    first = available_slots(COXS_BAZAR, MONDAY, booked=set())[0]
    assert first == datetime(2026, 11, 16, 11, 20, tzinfo=ZoneInfo("Asia/Dhaka"))
