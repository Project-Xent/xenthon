from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    invoked: int = -1


def update(s, msg):
    match msg:
        case ("invoke", i):
            return State(i)
    return s


def items_cell(i):
    return xt.card(
        xt.text(f"Item {i}", fontweight="semi_bold"),
        xt.text("Tap to invoke", fontsize=11),
        p=12, items="center",
    )


def view(s):
    inv = f"Invoked: {s.invoked}" if s.invoked >= 0 else "Tap a cell to invoke."
    return xt.column(
        common.header("ItemsView", "ItemsRepeater + layout + ItemContainer chrome. Here: a wrapping flow of 24 cards."),
        common.example("Flow layout with ItemInvoked (no selection chrome).", xt.column(
            xt.itemsview(h=360, itemh=96, itemw=140, gap=8, mode="none", invoked=True,
                         on_invoke=lambda i: ("invoke", i), virtual=xt.items(24, items_cell)),
            xt.text(inv, fontsize=13),
            gap=12, items="stretch",
        )),
        gap=20, items="stretch",
    )
