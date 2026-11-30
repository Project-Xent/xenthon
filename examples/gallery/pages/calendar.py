from dataclasses import dataclass, replace

import xenthon as xt

import common


def ymd(y, m, d):
    return y * 10000 + m * 100 + d


@dataclass(frozen=True)
class State:
    date: int = 20261014
    multi_count: int = 0


def update(s, msg):
    match msg:
        case ("select", date, True):
            return replace(s, date=date)
        case ("select", date, False):
            return replace(s, date=0) if s.date == date else s
        case ("multi", _, selected):
            return replace(s, multi_count=max(s.multi_count + (1 if selected else -1), 0))
    return s


def date_text(date):
    if date == 0:
        return "Nothing selected"
    return f"Selected: {date // 10000:04d}-{date // 100 % 100:02d}-{date % 100:02d}"


def view(s):
    multi = f"{s.multi_count} date{'' if s.multi_count == 1 else 's'} selected"
    return xt.column(
        common.header("CalendarView", "A month grid that scrolls through MinDate..MaxDate. The header button zooms out to the year and decade views, the arrows page by month, year or decade, and Ctrl+Up / Ctrl+Down switch views from the keyboard."),
        common.example("A CalendarView with single selection (the default).", common.demo(
            xt.calendar(date=s.date, mode="single", on_date=lambda d, on: ("select", d, on)), date_text(s.date),
        )),
        common.example("SelectionMode Multiple: each click toggles a date.", common.demo(
            xt.calendar(mode="multiple", on_date=lambda d, on: ("multi", d, on)), multi,
        )),
        common.example("MinDate and MaxDate limit the range; the arrows disable at the ends.", common.demo(
            xt.calendar(date=ymd(2026, 4, 15), mindate=ymd(2026, 3, 10), maxdate=ymd(2026, 7, 20)),
        )),
        common.example("A disabled CalendarView.", common.demo(xt.calendar(enabled=False))),
        gap=20, items="stretch",
    )
