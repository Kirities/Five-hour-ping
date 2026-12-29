"""Build a native automation request offline. Never schedule or send anything."""
import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

UTC = timezone.utc
PROMPT = "只回复一个小写英文单词 ping。不要调用工具、读取文件、创建任务或附加解释。"


def resolve_start(start: str, tz: ZoneInfo) -> datetime:
    """Convert an unambiguous local minute to a UTC instant."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}", start):
        raise ValueError("首轮时间应为 YYYY-MM-DDTHH:MM")
    local = datetime.strptime(start, "%Y-%m-%dT%H:%M")
    # A gap has no valid round trip. A fold has two distinct UTC instants.
    candidates = {local.replace(tzinfo=tz, fold=i).astimezone(UTC) for i in (0, 1)}
    valid = [t for t in candidates if t.astimezone(tz).replace(tzinfo=None) == local]
    if len(valid) != 1:
        raise ValueError("该本地时间不存在或有歧义，请避开夏令时切换时刻")
    return valid[0]


def build_request(start, zone, once=False, now=None):
    if not re.fullmatch(r"[A-Za-z0-9_+/-]+", zone):
        raise ValueError("请使用 IANA 时区名称")
    tz = ZoneInfo(zone)
    first = resolve_start(start, tz)
    if first <= (now or datetime.now(UTC)):
        raise ValueError("请指定未来的首轮时间")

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
        output["warning"] = "预览按实际经过五小时计算。跨夏令时请核对调度器返回的运行时间。"
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, metavar="YYYY-MM-DDTHH:MM")
    parser.add_argument("--zone", required=True, help="IANA time zone, e.g. Asia/Shanghai")
    parser.add_argument("--once", action="store_true", help="Generate a one-off test")
    args = parser.parse_args()
    try:
        result = build_request(args.start, args.zone, args.once)
    except (ValueError, ZoneInfoNotFoundError, OverflowError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
