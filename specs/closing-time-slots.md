# Spec: offer only appointment times a patient can use

## Goal
Clinics offer a slot that starts at closing time, and the Bangladesh clinics
offer times that have already passed.
Why this matters now: when WhatsApp booking opens to everyone, patients will
book wrong times and no one will notice, so we must fix it first.

## Context
- Code: `day_slots` and `available_slots` in `clinics/slots.py`.
- Tests: `tests/test_slots.py`. Add new ones at the bottom, under YOUR TESTS.
- A slot lasts 20 minutes (`SLOT_MINUTES`).
- Opening and closing times are in the clinic's own time zone:
  Asia/Baghdad or Asia/Dhaka.

## Behaviour
- An appointment must finish by closing time.
  Closes 16:00 -> last slot 15:40. Closes 12:10 -> last slot 11:40.
- A slot is offered only if it starts after the current time.
  At 11:10 -> first slot 11:20. At exactly 11:00 -> first slot 11:20.
- If `now` is not given, use the current time in the clinic's time zone,
  not the server's clock.
- If `now` has no time zone, treat it as the clinic's local time.
- If `now` has a time zone, compare the real moments.
  05:00 UTC is 11:00 in Bangladesh -> first slot 11:20.

## Limits
- Patients who already have a booking at closing time: this change leaves
  their bookings alone. The call centre phones them to give a new time.
- Do not change other code files, the 20-minute appointment length, or the
  clinics' opening and closing hours.
- Do not add new libraries.

## Acceptance criteria
- [ ] A clinic open 08:00 to 16:00 has 15:40 as its last slot.
- [ ] A clinic open 08:00 to 12:10 has 11:40 as its last slot.
- [ ] At exactly 11:00 clinic time, the first slot offered is 11:20.
- [ ] When `now` is 05:00 UTC, the first slot offered in Bangladesh is 11:20.
- [ ] All existing tests still pass, unchanged.

## Checks
Run: `python -m pytest -v && ruff check . && bandit -r clinics -q`
