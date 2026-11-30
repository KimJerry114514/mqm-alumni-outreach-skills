"""Compute 3B7 dates or export an approved reminder plan to iCalendar."""

import argparse
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def iso_date(raw):
    if not isinstance(raw, str):
        raise ValueError("Expected a YYYY-MM-DD date.")
    parsed = date.fromisoformat(raw)
    if parsed.isoformat() != raw:
        raise ValueError(f"Expected a YYYY-MM-DD date, got {raw!r}.")
    return parsed


def add_workdays(start, count, holidays):
    while count:
        start += timedelta(days=1)
        if start.weekday() < 5 and start not in holidays:
            count -= 1
    return start


def compute_dates(sent, holidays, follow_up=None):
    result = {
        "day_3b": add_workdays(sent, 3, holidays).isoformat(),
        "day_7b": add_workdays(sent, 7, holidays).isoformat(),
    }
    if follow_up is not None:
        if follow_up < sent:
            raise ValueError("Follow-up date precedes the first outreach date.")
        result["review_after_follow_up"] = add_workdays(follow_up, 3, holidays).isoformat()
    return result


def calendar_text(text):
    if not isinstance(text, str) or any(
        ord(char) < 32 and char not in "\r\n\t" for char in text
    ):
        raise ValueError("Calendar text must be free of unsupported control characters.")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold_line(line):
    parts = []
    current = bytearray()
    for char in line:
        encoded = char.encode("utf-8")
        if len(current) + len(encoded) > 75:
            parts.append(bytes(current))
            current = bytearray(b" ")
        current.extend(encoded)
    parts.append(bytes(current))
    return b"\r\n".join(parts)


def utc_timestamp(value):
    return value.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def render_calendar(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get("reminders"), list):
        raise ValueError("Expected a JSON object with a reminders array.")
    if not plan["reminders"]:
        raise ValueError("The plan contains no reminders.")
    zone_name = plan.get("time_zone")
    clock = plan.get("time")
    if not isinstance(zone_name, str) or not isinstance(clock, str):
        raise ValueError("The plan requires time_zone and time.")
    zone = ZoneInfo(zone_name)
    local_time = time.fromisoformat(clock)
    if local_time.strftime("%H:%M") != clock:
        raise ValueError("Expected a local HH:MM time.")

    stamp = utc_timestamp(datetime.now(timezone.utc))
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Agent Skills//3B7 Follow-Up//EN"]
    seen = set()
    for item in plan["reminders"]:
        if not isinstance(item, dict):
            raise ValueError("Each reminder must be a JSON object.")
        key, title = item.get("key"), item.get("title")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("Reminder keys must be nonempty and unique.")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Reminder title is required.")
        seen.add(key)

        due = iso_date(item.get("date"))
        start = datetime.combine(due, local_time, tzinfo=zone)
        if start.utcoffset() != start.replace(fold=1).utcoffset():
            raise ValueError(f"{due} {clock} is ambiguous or skipped in {zone_name}.")
        uid = sha256(key.encode("utf-8")).hexdigest()
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{uid}@3b7-follow-up.local",
            f"DTSTAMP:{stamp}",
            f"DTSTART:{utc_timestamp(start)}",
            "DURATION:PT10M",
            "CLASS:PRIVATE",
            "TRANSP:TRANSPARENT",
            f"SUMMARY:{calendar_text(title)}",
            f"DESCRIPTION:{calendar_text(item.get('note', ''))}",
            "BEGIN:VALARM",
            "ACTION:DISPLAY",
            "TRIGGER:PT0S",
            "DESCRIPTION:Check your networking follow-up",
            "END:VALARM",
            "END:VEVENT",
        ])
    lines.append("END:VCALENDAR")
    return b"\r\n".join(fold_line(line) for line in lines) + b"\r\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    dates = commands.add_parser("dates", help="Calculate dates from actual outreach.")
    dates.add_argument("sent", type=iso_date)
    dates.add_argument("--holiday", action="append", type=iso_date, default=[])
    dates.add_argument("--follow-up", type=iso_date)
    ics = commands.add_parser("ics", help="Export reminders to a new calendar file.")
    ics.add_argument("plan", type=Path)
    ics.add_argument("output", type=Path)

    args = parser.parse_args()
    try:
        if args.command == "dates":
            print(json.dumps(compute_dates(args.sent, set(args.holiday), args.follow_up)))
        else:
            calendar = render_calendar(json.loads(args.plan.read_bytes()))
            with args.output.open("xb") as output:
                output.write(calendar)
    except (OSError, ValueError, ZoneInfoNotFoundError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
