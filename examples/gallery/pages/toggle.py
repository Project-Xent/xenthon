from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    on: bool = False
    working: bool = False


def update(s, msg):
    match msg:
        case ("light", v):
            return replace(s, on=v)
        case ("work", v):
            return replace(s, working=v)
    return s


def view(s):
    return xt.column(
        common.header("ToggleSwitch", "Use a ToggleSwitch for binary on/off settings that take effect immediately."),
        common.example("A simple ToggleSwitch.", common.demo(
            xt.toggleswitch(checked=s.on, on_change=lambda v: ("light", v)),
            "The lights are on." if s.on else "The lights are off.",
        )),
        common.example("A ToggleSwitch with custom Header, OnContent, and OffContent.", common.demo(
            xt.toggleswitch(checked=s.working, header="Toggle work", oncontent="Working", offcontent="Do work",
                            on_change=lambda v: ("work", v)),
            "Working" if s.working else "Do work",
        )),
        gap=20, items="stretch",
    )
