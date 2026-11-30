from dataclasses import dataclass

import xenthon as xt

import common

FONTS = ["Arial", "Calibri", "Cambria", "Consolas", "Courier New", "Georgia", "Segoe UI", "Tahoma", "Times New Roman", "Verdana"]


@dataclass(frozen=True)
class State:
    sel: int = -1


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def view(s):
    status = f"Font: {FONTS[s.sel]}" if s.sel >= 0 else "Pick a font."
    return xt.column(
        common.header("ListBox", "The bordered list surface with accent-filled selection."),
        common.example("Selection fills the row with the accent at WinUI's 0.6/0.8/0.9 opacities.", xt.row(
            xt.listbox(w=260, h=320, itemh=40, sel=s.sel, on_select=lambda i: ("select", i),
                       virtual=xt.items(len(FONTS), lambda i: xt.text(FONTS[i]))),
            xt.text(status, fontsize=13),
            gap=16, wrap="wrap",
        )),
        gap=20, items="stretch",
    )
