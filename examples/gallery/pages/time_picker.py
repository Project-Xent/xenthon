from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    t12: int = 14 * 60 + 30
    t24: int = 9 * 60


def update(s, msg):
    match msg:
        case ("pick12", t):
            return replace(s, t12=t)
        case "clear":
            return replace(s, t12=-1)
        case ("pick24", t):
            return replace(s, t24=t)
    return s


def time_text(minutes):
    if minutes < 0:
        return "(no time)"
    return f"Picked: {minutes // 60:02d}:{minutes % 60:02d}"


def view(s):
    return xt.column(
        common.header("TimePicker", "Like the DatePicker, a button over a flyout of looping selectors. The clock follows Windows.Globalization DateTimeFormatter unless 12 or 24 hours is specified, and SelectedTime is nullable."),
        common.example("A 12-hour TimePicker with nullable SelectedTime.", common.demo(
            xt.row(
                xt.timepicker(header="Alarm", time=s.t12, clock="h12", on_value=lambda t: ("pick12", t)),
                xt.button("Clear time", on_invoke="clear"),
                gap=12, items="end",
            ), time_text(s.t12),
        )),
        common.example("A 24-hour clock with a 15 minute increment.", common.demo(
            xt.timepicker(header="Departure", time=s.t24, clock="h24", step=15, on_value=lambda t: ("pick24", t)), time_text(s.t24),
        )),
        common.example("With no time each column shows its name.", common.demo(xt.timepicker(header="Reminder"))),
        common.example("A disabled TimePicker.", common.demo(xt.timepicker(header="Disabled", time=8 * 60, enabled=False))),
        gap=20, items="stretch",
    )
