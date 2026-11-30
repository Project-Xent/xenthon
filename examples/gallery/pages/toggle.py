from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    on: bool = False


def update(s, msg):
    match msg:
        case ("light", v):
            return State(v)
    return s


def view(s):
    return xt.column(
        common.header("ToggleSwitch", "Use a ToggleSwitch for binary on/off settings that take effect immediately."),
        common.example("A simple ToggleSwitch.", common.demo(
            xt.row(
                xt.toggleswitch(checked=s.on, on_change=lambda v: ("light", v)),
                xt.text("On" if s.on else "Off"),
                gap=12, items="center",
            ),
            "The lights are on." if s.on else "The lights are off.",
        )),
        gap=20, items="stretch",
    )
