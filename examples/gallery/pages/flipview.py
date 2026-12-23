from dataclasses import dataclass, replace

import xenthon as xt

import common

TITLES = ["Sunrise", "Forest", "Ocean", "Dunes", "Aurora"]


@dataclass(frozen=True)
class State:
    page: int = 0
    wrap: int = 0
    endless: int = 0


def update(s, msg):
    match msg:
        case ("select", i):
            return replace(s, page=i)
        case ("wrap", i):
            return replace(s, wrap=i)
        case ("endless", i):
            return replace(s, endless=i)
    return s


def flip_page(i):
    return xt.card(
        xt.text(TITLES[i], fontsize=32, fontweight="semi_bold"),
        xt.text(f"Page {i + 1} of 5", fontsize=13),
        items="center", justify="center",
    )


def view(s):
    select = lambda i: ("select", i)
    return xt.column(
        common.header("FlipView", "One page at a time: hover for the nav arrows, use the wheel or arrow keys, or drive it from the PipsPager below — both post the same message."),
        common.example("FlipView + PipsPager sharing one selected index.", xt.column(
            xt.flip(*[flip_page(i) for i in range(5)], w=560, h=300, sel=s.page, on_select=select),
            xt.pips(nitem=5, sel=s.page, nav="on_hover", on_select=select),
            gap=12, items="center",
        )),
        common.example("PipsPager with Wrap, PreviousButton=Visible, NextButton=OnHover.", common.demo(
            xt.pips(nitem=5, sel=s.wrap, wrap="wrap", prevvis="visible", nextvis="on_hover", on_select=lambda i: ("wrap", i)),
            f"Page {s.wrap + 1} of 5",
        )),
        common.example("PipsPager without a known page count: a negative count keeps adding pages.", common.demo(
            xt.pips(nitem=-1, sel=s.endless, prevvis="visible", nextvis="visible", on_select=lambda i: ("endless", i)),
            f"Page {s.endless + 1}",
        )),
        gap=20, items="stretch",
    )
