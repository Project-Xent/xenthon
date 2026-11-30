from dataclasses import dataclass

import xenthon as xt

import common

CHECKED, INDETERMINATE = 1, 2


@dataclass(frozen=True)
class State:
    two: bool = False
    three: int = INDETERMINATE
    enabled: bool = False


def update(s, msg):
    match msg:
        case ("two", v):
            return State(v, s.three, s.enabled)
        case ("three", v):
            return State(s.two, v, s.enabled)
        case ("enabled", v):
            return State(s.two, s.three, v)
    return s


def view(s):
    three = {CHECKED: "Checked", INDETERMINATE: "Indeterminate"}.get(s.three, "Unchecked")
    return xt.column(
        common.header("CheckBox", "CheckBox controls let the user select a combination of binary options."),
        common.example("A 2-state CheckBox.", common.demo(
            xt.checkbox("Two-state CheckBox", checked=s.two, on_change=lambda v: ("two", v)),
            "Checked" if s.two else "Unchecked",
        )),
        common.example("A 3-state CheckBox: a click cycles unchecked, checked, indeterminate.", common.demo(
            xt.checkbox("Three-state CheckBox", checked=s.three == CHECKED, indeterminate=s.three == INDETERMINATE,
                        threestate=True, on_state=lambda v: ("three", v)),
            three,
        )),
        common.example("CheckBoxes can be disabled.", common.card(
            xt.checkbox("Enabled option", checked=s.enabled, on_change=lambda v: ("enabled", v)),
            xt.checkbox("Disabled option", enabled=False),
            xt.checkbox("Disabled and checked", checked=True, enabled=False),
        )),
        gap=20, items="stretch",
    )
