"""When the weekly sprint report goes out."""
from datetime import datetime, timedelta

WEEKLY_REPORT_WEEKDAY, WEEKLY_REPORT_HOUR, WEEKLY_REPORT_MINUTE = 0, 6, 15     # Monday 06:15 UTC


def latest_week_boundary(now: datetime) -> datetime:
    """The most recent Monday 06:15 UTC at or before `now` (naive UTC in and out)."""
    boundary = (now - timedelta(days=(now.weekday() - WEEKLY_REPORT_WEEKDAY) % 7)).replace(
        hour=WEEKLY_REPORT_HOUR, minute=WEEKLY_REPORT_MINUTE, second=0, microsecond=0)
    return boundary if boundary <= now else boundary - timedelta(days=7)
