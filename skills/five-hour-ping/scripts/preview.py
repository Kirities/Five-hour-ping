"""Build a native automation request offline. Never schedule or send anything."""
import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

UTC = timezone.utc
RESET_MARGIN = timedelta(minutes=5)
PROMPT = "Read UTC once with the clock tool and reply only with ping HH:MM UTC. If unavailable, reply only ping. No other tools or actions."


def resolve_start(start: str, tz: ZoneInfo) -> datetime:
    """Convert an unambiguous local minute to a UTC instant."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}", start):
        raise ValueError("Use YYYY-MM-DDTHH:MM for the first run.")
    local = datetime.strptime(start, "%Y-%m-%dT%H:%M")
    # A gap has no valid round trip. A fold has two distinct UTC instants.
    candidates = {local.replace(tzinfo=tz, fold=i).astimezone(UTC) for i in (0, 1)}
    valid = [t for t in candidates if t.astimezone(tz).replace(tzinfo=None) == local]
    if len(valid) != 1:
        raise ValueError("This local time is missing or ambiguous. Choose a time outside the clock change.")
    return valid[0]


def build_request(start, zone, once=False, now=None, *, reset=None):
    if not re.fullmatch(r"[A-Za-z0-9_+/-]+", zone):
        raise ValueError("Use an IANA time zone name.")
    tz = ZoneInfo(zone)
    now = now or datetime.now(UTC)
    if reset is not None and start is not None:
        raise ValueError("Choose either a first run or a reset time.")
    if start is None:
        if reset is None:
            first = now.astimezone(UTC).replace(second=0, microsecond=0) + timedelta(minutes=2)
        else:
            anchor = resolve_start(reset, tz)
            if anchor < now:
                raise ValueError("The reset time is in the past.")
            # Native tasks can start a few minutes ahead of the scheduled time.
            first = anchor + RESET_MARGIN
        # A TZID plus a local time cannot distinguish both halves of a fold.
        local = first.astimezone(tz)
        while local.replace(fold=0).utcoffset() != local.replace(fold=1).utcoffset():
            first += timedelta(minutes=1)
            local = first.astimezone(tz)
    else:
        first = resolve_start(start, tz)
    if first <= now:
        raise ValueError("Choose a start time in the future.")

    local = first.astimezone(tz)
    lines = ["BEGIN:VEVENT", f"DTSTART;TZID={zone}:{local:%Y%m%dT%H%M%S}"]
    if not once:
        lines.append("RRULE:FREQ=HOURLY;INTERVAL=5")
    lines.append("END:VEVENT")

    times = [
        (first + timedelta(hours=i * 5)).astimezone(tz)
        for i in range(1 if once else 3)
    ]
    output = {
        "request": {
            "title": "Five Hour Ping · Test" if once else "Five Hour Ping",
            "prompt": PROMPT,
            "default_timezone": zone,
            "schedule": "\n".join(lines),
            "thread_mode": "existing_chat",
            "timing_mode": "exact_schedule",
        },
        "preview": [t.isoformat(timespec="minutes") for t in times],
    }
    if len({t.utcoffset() for t in times}) > 1:
        output["warning"] = "Preview uses elapsed hours. Check scheduled times across the clock change."
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    timing = parser.add_mutually_exclusive_group()
    timing.add_argument("--reset", metavar="YYYY-MM-DDTHH:MM", help="Start five minutes after a known reset")
    timing.add_argument("--start", metavar="YYYY-MM-DDTHH:MM", help="Default: start shortly")
    parser.add_argument("--zone", required=True, help="IANA time zone, e.g. Asia/Shanghai")
    parser.add_argument("--once", action="store_true", help="Generate a one-off test")
    args = parser.parse_args()
    try:
        result = build_request(args.start, args.zone, args.once, reset=args.reset)
    except (ValueError, ZoneInfoNotFoundError, OverflowError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
