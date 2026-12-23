from dataclasses import dataclass, replace

import xenthon as xt

import common


def ymd(y, m, d):
    return y * 10000 + m * 100 + d


D = xt.CalendarDisplayMode
MODE_NAMES = {D.MONTH: "Month", D.YEAR: "Year", D.DECADE: "Decade"}
PRESET = (20260410, 20260415, 20260422)
BLACKOUT = (20260412, 20260418)
DENSITIES = (
    (20260415, (0x3B82F6FF, 0x10B981FF, 0xF59E0BFF)),
    (20260420, (0xEF4444FF, 0x8B5CF6FF)),
)


@dataclass(frozen=True)
class State:
    date: int = 20261014
    multi: tuple = ()
    display: int = D.MONTH
    loaded: tuple = (0, 0)
    loaded_off: tuple = ()


def blackout_for(first, last):
    out = []
    y, m = first // 10000, first // 100 % 100
    while (y, m) <= (last // 10000, last // 100 % 100):
        out += [ymd(y, m, day) for day in (5, 15, 25)]
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)
    return tuple(out)


def update(s, msg):
    match msg:
        case ("select", date, True):
            return replace(s, date=date)
        case ("select", date, False):
            return replace(s, date=0) if s.date == date else s
        case ("multi", date, selected):
            rest = tuple(d for d in s.multi if d != date)
            return replace(s, multi=rest + (date,) if selected else rest)
        case "preset":
            return replace(s, multi=PRESET)
        case "clear":
            return replace(s, multi=())
        case ("display", mode):
            return replace(s, display=mode)
        case ("range", first, last):
            return replace(s, loaded=(first, last), loaded_off=blackout_for(first, last))
    return s


def date_text(date):
    if date == 0:
        return "Nothing selected"
    return f"Selected: {date // 10000:04d}-{date // 100 % 100:02d}-{date % 100:02d}"


def view(s):
    multi = f"{len(s.multi)} date{'' if len(s.multi) == 1 else 's'} selected"
    return xt.column(
        common.header("CalendarView", "A month grid that scrolls through MinDate..MaxDate. The header button zooms out to the year and decade views, the arrows page by month, year or decade, and Ctrl+Up / Ctrl+Down switch views from the keyboard."),
        common.example("A CalendarView with single selection (the default).", common.demo(
            xt.calendar(date=s.date, mode="single", on_date=lambda d, on: ("select", d, on)), date_text(s.date),
        )),
        common.example("SelectionMode Multiple with controlled SelectedDates.", common.demo(
            xt.column(
                xt.row(xt.button("Select 3 dates", on_invoke="preset"), xt.button("Clear dates", on_invoke="clear"), gap=8),
                xt.calendar(mode="multiple", selecteddates=s.multi, on_date=lambda d, on: ("multi", d, on)),
                gap=12,
            ), multi,
        )),
        common.example("Controlled DisplayMode, 4 weeks in view, group labels, blackout dates, and density bars.", common.demo(
            xt.column(
                xt.row(*[xt.button(name, on_invoke=("display", mode)) for mode, name in MODE_NAMES.items()], gap=8),
                xt.calendar(
                    date=ymd(2026, 4, 15), mindate=ymd(2026, 3, 10), maxdate=ymd(2026, 7, 20),
                    weeks=4, grouplabel=True, dayofweekformat="{dayofweek.abbreviated}", display=s.display,
                    blackoutdates=BLACKOUT, densities=DENSITIES, on_displaychanged=lambda m: ("display", m),
                ),
                gap=12,
            ), f"DisplayMode: {MODE_NAMES[s.display]}",
        )),
        common.example("The visible range is announced before it shows; the 5th, 15th and 25th are blacked out for that range only.", common.demo(
            xt.calendar(date=ymd(2026, 4, 10), blackoutdates=s.loaded_off, on_visiblerange=lambda a, b: ("range", a, b)),
            f"Loaded: {s.loaded[0]:08d} to {s.loaded[1]:08d}",
        )),
        common.example("A disabled CalendarView.", common.demo(xt.calendar(enabled=False))),
        gap=20, items="stretch",
    )
