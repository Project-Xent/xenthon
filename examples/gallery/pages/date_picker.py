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
    return s


def date_text(date):
    if date == 0:
        return "(no date)"
    return f"Picked: {date // 10000:04d}-{date // 100 % 100:02d}-{date % 100:02d}"


def view(s):
    return xt.column(
        common.header("DatePicker", "A button that shows the date in the system locale's order. It opens a flyout of looping selectors, and the date is only committed when the check button (or Enter) accepts it."),
        common.example("A DatePicker with a header. Escape or a click outside dismisses it unchanged.", common.demo(
            xt.datepicker(header="Pick a date", date=s.date, on_value=lambda d: ("pick", d)), date_text(s.date),
        )),
        common.example("With no date each column shows its name.", common.demo(xt.datepicker(header="Birthday"))),
        common.example("Years are limited to a range with MinYear and MaxYear.", common.demo(
            xt.datepicker(header="2024 to 2030", date=20270615, minyear=2024, maxyear=2030),
        )),
        common.example("A disabled DatePicker.", common.demo(xt.datepicker(header="Disabled", date=s.date, enabled=False))),
        gap=20, items="stretch",
    )
