from dataclasses import dataclass

import xenthon as xt

import common

ITEMS = ["Option A", "Option B", "Option C"]


@dataclass(frozen=True)
class State:
    sel: int = 0


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def view(s):
    status = ITEMS[s.sel] if 0 <= s.sel < len(ITEMS) else "Nothing selected"
    return xt.column(
        common.header("RadioButtons", "A grouped set of mutually exclusive radio options — one control, one selection index."),
        common.example("A RadioButtons group with a header.", common.demo(
            xt.radiogroup(sel=s.sel, on_select=lambda i: ("select", i), header="Background", items=ITEMS),
            f"Selected: {status}",
        )),
        gap=20, items="stretch",
    )
