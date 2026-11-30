from dataclasses import dataclass

import xenthon as xt

import common

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SPEEDS = ["Slowest", "Slow", "Normal", "Fast", "Fastest"]


@dataclass(frozen=True)
class State:
    sel: int = 3


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def view(s):
    return xt.column(
        common.header("LoopingSelector", "A LoopingSelector is the wheel the date and time pickers spin. It snaps to whole items, so whichever item comes to rest in the middle is the selection."),
        common.example("A looping wheel. Spinning past either end carries on from the other.", common.demo(
            xt.looping(w=140, h=200, items=MONTHS, sel=s.sel, wrap=True, on_select=lambda i: ("select", i)),
            MONTHS[s.sel % len(MONTHS)],
        )),
        common.example("Without looping the wheel stops at the first and last item.", common.demo(
            xt.looping(w=140, h=200, items=SPEEDS, sel=2),
        )),
        common.example("A disabled LoopingSelector.", common.demo(
            xt.looping(w=140, h=200, items=MONTHS, sel=0, wrap=True, enabled=False),
        )),
        gap=20, items="stretch",
    )
