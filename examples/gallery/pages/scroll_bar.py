from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    v: float = 200.0
    h: float = 0.0


def update(s, msg):
    match msg:
        case ("v", x):
            return replace(s, v=x)
        case ("h", x):
            return replace(s, h=x)
    return s


def view(s):
    return xt.column(
        common.header("ScrollBar", "A ScrollBar reports where the user asked to scroll to; it moves nothing on its own. ViewportSize is in the same units as the range and decides how much of the track the thumb covers."),
        common.example("A vertical ScrollBar over a range of 1000 with a viewport of 200.", common.demo(
            xt.scrollbar(h=200, max=1000, value=s.v, viewport=200, on_change=lambda x: ("v", x)), f"{s.v:.0f}",
        )),
        common.example("A horizontal ScrollBar. Page steps come from LargeChange, the line buttons from SmallChange.", common.demo(
            xt.scrollbar(w=300, dir="row", max=500, value=s.h, viewport=100, smallchange=5, largechange=100,
                         on_change=lambda x: ("h", x)),
            f"{s.h:.0f}",
        )),
        common.example("A disabled ScrollBar.", common.demo(
            xt.scrollbar(h=200, max=1000, value=300, viewport=200, enabled=False),
        )),
        gap=20, items="stretch",
    )
