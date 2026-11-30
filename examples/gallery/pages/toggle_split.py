from dataclasses import dataclass

import xenthon as xt

import common

LAST = {"primary": "(primary click)", "left": "Align left", "center": "Align center", "right": "Align right"}


@dataclass(frozen=True)
class State:
    checked: bool = False
    last: str = "primary"


def update(s, msg):
    match msg:
        case ("toggle", v):
            return State(v, s.last)
        case "click":
            return State(s.checked, "primary")
        case ("menu", align):
            return State(s.checked, align)
    return s


def view(s):
    state = "On" if s.checked else "Off"
    return xt.column(
        common.header("ToggleSplitButton", "The left zone toggles checked state; the chevron opens a menu of secondary actions."),
        common.example("Toggle + menu split button.", common.demo(
            xt.togglesplit("Bold", icon="Bold", checked=s.checked, on_change=lambda v: ("toggle", v), on_invoke="click", menu=[
                {"label": "Align left", "on_invoke": ("menu", "left")},
                {"label": "Align center", "on_invoke": ("menu", "center")},
                {"label": "Align right", "on_invoke": ("menu", "right")},
            ]),
            f"{state} — {LAST[s.last]}",
        )),
        gap=20, items="stretch",
    )
