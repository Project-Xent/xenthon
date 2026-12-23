from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    page: int = 0
    number: int = 0
    combo: int = 0


def update(s, msg):
    match msg:
        case ("page" | "number" | "combo" as strip, i):
            return replace(s, **{strip: i})
    return s


def view(s):
    return xt.column(
        common.header("PagerControl", "A numeric/arrow pager (distinct from the dot PipsPager): First/Previous/Next/Last buttons around a number panel with ellipses, a NumberBox, or a ComboBox."),
        common.example("Number panel (32 pages) with First/Last buttons.", common.card(
            xt.pager(nitem=32, sel=s.page, display="button_panel", first="visible", last="visible", on_select=lambda i: ("page", i)),
            xt.text(f"Page {s.page + 1} of 32", fontsize=13),
            gap=12, items="start",
        )),
        common.example("NumberBox display.", xt.pager(nitem=32, sel=s.number, display="number_box", on_select=lambda i: ("number", i))),
        common.example("ComboBox display.", xt.pager(nitem=32, sel=s.combo, display="combo_box", on_select=lambda i: ("combo", i))),
        gap=20, items="stretch",
    )
