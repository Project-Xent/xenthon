from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    basic: float = 50.0
    step: float = 800.0
    tick: float = 40.0
    vert: float = 40.0
    lo: float = 30.0
    hi: float = 70.0
    reversed: float = 30.0
    drags: int = 0
    dragging: bool = False


def update(s, msg):
    match msg:
        case ("basic", v):
            return replace(s, basic=v)
        case ("step", v):
            return replace(s, step=v)
        case ("tick", v):
            return replace(s, tick=v)
        case ("vert", v):
            return replace(s, vert=v)
        case ("range", lo, hi):
            return replace(s, lo=lo, hi=hi)
        case ("reversed", v):
            return replace(s, reversed=v)
        case ("drag", True):
            return replace(s, dragging=True)
        case ("drag", False):
            return replace(s, dragging=False, drags=s.drags + 1)
    return s


def view(s):
    return xt.column(
        common.header("Slider", "Use a Slider when users should be able to set a value along a continuous or stepped range."),
        common.example("A simple Slider.", common.demo(
            xt.slider(w=300, value=s.basic, on_change=lambda v: ("basic", v)), f"{s.basic:.0f}",
        )),
        common.example("A Slider with range and steps specified.", common.demo(
            xt.slider(w=300, min=500, max=1000, value=s.step, step=10, smallchange=10, largechange=100,
                      on_change=lambda v: ("step", v)),
            f"{s.step:.0f}",
        )),
        common.example("A Slider with tick marks.", common.demo(
            xt.slider(w=300, value=s.tick, tick=20, tickplace="outside", snapsto="ticks", on_change=lambda v: ("tick", v)),
            f"{s.tick:.0f}",
        )),
        common.example("A vertical Slider: arrow keys move it, the minimum sits at the bottom.", common.demo(
            xt.slider(h=180, value=s.vert, dir="column", tick=20, tickplace="outside", on_change=lambda v: ("vert", v)),
            f"{s.vert:.0f}",
        )),
        common.example("A range Slider: two thumbs that cannot cross, each reachable with Tab.", common.demo(
            xt.slider(w=300, range=True, rangestart=s.lo, rangeend=s.hi, tick=10, tickplace="outside",
                      on_range=lambda lo, hi: ("range", lo, hi),
                      on_thumbstart=lambda _: ("drag", True), on_thumbend=lambda _: ("drag", False)),
            f"{s.lo:.0f} - {s.hi:.0f} | drags: {s.drags}{' (dragging)' if s.dragging else ''}",
        )),
        common.example("A reversed Slider with a Header and no thumb tooltip.", common.demo(
            xt.slider(w=300, value=s.reversed, reversed=True, thumbtip=False, header="Volume",
                      on_change=lambda v: ("reversed", v)),
            f"{s.reversed:.0f}",
        )),
        gap=20, items="stretch",
    )
