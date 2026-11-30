from dataclasses import dataclass

import xenthon as xt

import common

TITLES = ["Sunrise", "Forest", "Ocean", "Dunes", "Aurora"]


@dataclass(frozen=True)
class State:
    page: int = 0


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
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
        gap=20, items="stretch",
    )
