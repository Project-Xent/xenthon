from dataclasses import dataclass

import xenthon as xt

import common

ITEMS = [("List", "All"), ("MusicNote", "Music"), ("Video", "Video"), ("Pictures", "Photos")]


@dataclass(frozen=True)
class State:
    sel: int = 0


def update(s, msg):
    match msg:
        case ("select", i):
            return State(i)
    return s


def view(s):
    status = f"Filter: {ITEMS[s.sel][1]}" if 0 <= s.sel < len(ITEMS) else "No filter selected."
    return xt.column(
        common.header("SelectorBar", "A horizontal strip of pill toggles — one selected item at a time."),
        common.example("Icon+text selector items.", common.demo(
            xt.selector(items=ITEMS, sel=s.sel, on_select=lambda i: ("select", i)), status,
        )),
        gap=20, items="stretch",
    )
