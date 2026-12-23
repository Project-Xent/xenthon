from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    date: int = 20261012


def update(s, msg):
    match msg:
        case ("pick", d):
            return State(d)
        case "clear":
            return State(0)
    return s


def date_text(date):
    if date == 0:
        return "(no date)"
    return f"Picked: {date // 10000:04d}-{date // 100 % 100:02d}-{date % 100:02d}"


def view(s):
    return xt.column(
        common.header("DatePicker", "A button that shows the date in the system locale's order. It opens a flyout of looping selectors, and the date is only committed when the check button (or Enter) accepts it."),
        common.example("A DatePicker with nullable SelectedDate. Clear resets it to empty placeholders.", common.demo(
            xt.row(
                xt.datepicker(header="Pick a date", date=s.date, on_value=lambda d: ("pick", d)),
                xt.button("Clear date", on_invoke="clear"),
                gap=12, items="end",
            ), date_text(s.date),
        )),
        common.example("Column visibility, custom format templates, and CalendarIdentifier.", common.demo(
            xt.row(
                xt.datepicker(header="Card expiry (Month / Year)", date=20280901, dayvisible=False,
                              monthformat="{month.abbreviated}", yearformat="{year.full}"),
                xt.datepicker(header="JapaneseCalendar", date=20260501, calendarid="JapaneseCalendar"),
                gap=16, wrap="wrap",
            ),
        )),
        common.example("With no date each column shows its name.", common.demo(xt.datepicker(header="Birthday"))),
        common.example("Years are limited to a range with MinYear and MaxYear.", common.demo(
            xt.datepicker(header="2024 to 2030", date=20270615, minyear=2024, maxyear=2030),
        )),
        common.example("A disabled DatePicker.", common.demo(xt.datepicker(header="Disabled", date=20261012, enabled=False))),
        gap=20, items="stretch",
    )
