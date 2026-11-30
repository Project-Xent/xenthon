from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    page: int = 0


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def view(s):
    select = lambda i: ("select", i)
    return xt.column(
        common.header("PagerControl", "A numeric/arrow pager (distinct from the dot PipsPager): First/Previous/Next/Last buttons around a number panel with ellipses, a NumberBox, or a ComboBox."),
        common.example("Number panel (32 pages) with First/Last buttons.", common.card(
            xt.pager(nitem=32, sel=s.page, display="button_panel", first="visible", last="visible", on_select=select),
            xt.text(f"Page {s.page + 1} of 32", fontsize=13),
            gap=12, items="start",
        )),
        common.example("NumberBox display.", xt.pager(nitem=32, sel=s.page, display="number_box", on_select=select)),
        common.example("ComboBox display.", xt.pager(nitem=32, sel=s.page, display="combo_box", on_select=select)),
        gap=20, items="stretch",
    )
