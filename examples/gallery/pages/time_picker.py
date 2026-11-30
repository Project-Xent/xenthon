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
        case ("pick24", t):
            return replace(s, t24=t)
    return s


def time_text(minutes):
    return f"Picked: {minutes // 60:02d}:{minutes % 60:02d}"


def view(s):
    return xt.column(
        common.header("TimePicker", "Like the DatePicker, a button over a flyout of looping selectors. The clock follows the system unless the control says 12 or 24 hours, and the minutes step by the minute increment."),
        common.example("A 12-hour TimePicker.", common.demo(
            xt.timepicker(header="Alarm", time=s.t12, clock="h12", on_value=lambda t: ("pick12", t)), time_text(s.t12),
        )),
        common.example("A 24-hour clock with a 15 minute increment.", common.demo(
            xt.timepicker(header="Departure", time=s.t24, clock="h24", step=15, on_value=lambda t: ("pick24", t)), time_text(s.t24),
        )),
        common.example("With no time each column shows its name.", common.demo(xt.timepicker(header="Reminder"))),
        common.example("A disabled TimePicker.", common.demo(xt.timepicker(header="Disabled", time=8 * 60, enabled=False))),
        gap=20, items="stretch",
    )
