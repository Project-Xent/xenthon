from dataclasses import dataclass

import xenthon as xt

import common

GRID_GROUPS = [7, 12, 3, 18, 5, 9, 14, 2, 11, 6]


@dataclass(frozen=True)
class State:
    sel: int = -1


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def grid_cell(i):
    return xt.column(
        xt.text(str(i), fontsize=20, fontweight="semi_bold"),
        xt.text(f"Item {i}", fontsize=11),
        items="center", justify="center",
    )


def grid_header(group):
    return xt.text(f"Group {group + 1}")


def view(s):
    status = f"Selected cell: {s.sel}" if s.sel >= 0 else "Nothing selected yet."
    return xt.column(
        common.header("GridView", "The same virtualized items host wrapping cells across auto-fit columns. Arrow keys navigate in 2D; the selection ring is the WinUI accent border."),
        common.example("10,000 uniform cells; columns follow the width.", xt.column(
            xt.gridview(h=420, itemh=104, itemw=152, sel=s.sel, on_select=lambda i: ("select", i),
                        virtual=xt.items(10000, grid_cell)),
            xt.text(status, fontsize=13),
            gap=12, items="stretch",
        )),
        common.example("Grouped: each group starts a new row under its header; headers stick while the group is in view.", xt.gridview(
            h=420, itemh=104, itemw=152, sel=-1,
            groups=(GRID_GROUPS, grid_header), virtual=xt.items(0, grid_cell),
        )),
        gap=20, items="stretch",
    )
