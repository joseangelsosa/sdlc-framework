"""Formatea límites de uso transitorios sin guardar datos de cuenta."""
import argparse
from datetime import datetime, timezone
import math
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def remaining(used):
    if isinstance(used, bool) or not isinstance(used, (int, float)) or not math.isfinite(used):
        return "no disponible"
    return f"{max(0, min(100, 100 - used)):g} %"


def reset_label(reset, zone, now):
    if (isinstance(reset, bool) or not isinstance(reset, (int, float))
            or not math.isfinite(reset) or reset <= now.timestamp() or not zone):
        return None
    try:
        local_zone = ZoneInfo(zone)
        when = datetime.fromtimestamp(reset, local_zone)
        today = now.astimezone(local_zone).date()
    except (ValueError, OverflowError, OSError, ZoneInfoNotFoundError, TypeError):
        return None
    label = zone.rsplit("/", 1)[-1].replace("_", " ")
    date = when.strftime("%d/%m/%Y ") if when.date() != today else ""
    return f"{date}{when:%H:%M} ({label})"


def format_notice(five_used=None, weekly_used=None, reset=None, zone=None, now=None):
    now = now or datetime.now(timezone.utc)
    five = f"5 h: {remaining(five_used)}"
    restart = reset_label(reset, zone, now)
    if restart:
        five += f", reinicio a las {restart}"
    return f"{five}. Semanal: {remaining(weekly_used)}."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--five-used", type=float)
    parser.add_argument("--weekly-used", type=float)
    parser.add_argument("--reset", type=float)
    parser.add_argument("--timezone")
    args = parser.parse_args()
    print(format_notice(args.five_used, args.weekly_used, args.reset, args.timezone))


if __name__ == "__main__":
    main()
