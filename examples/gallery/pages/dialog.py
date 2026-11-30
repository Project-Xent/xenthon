from dataclasses import dataclass

import xenthon as xt

import common

RESULTS = ["Cancelled", "Deleted", "Secondary"]


@dataclass(frozen=True)
class State:
    open: bool = False
    result: int = -1


def update(s, msg):
    match msg:
        case "open":
            return State(True, s.result)
        case ("result", r):
            return State(False, r)
    return s


def view(s):
    result = RESULTS[s.result] if 0 <= s.result <= 2 else "(none yet)"
    return xt.column(
        common.header("ContentDialog", "A modal dialog controlled by the model: open while a flag is true."),
        common.example("A dialog with Delete / Cancel buttons. Cancel is the default.", common.demo(
            xt.button("Show dialog", on_invoke="open"), f"Last result: {result}",
        )),
        xt.dialog(
            "Delete file?",
            xt.text("This file will be permanently removed. This cannot be undone.", fontsize=14),
            open=s.open, primary="Delete", close="Cancel", default_button="close", w=400, contenth=56,
            on_close=lambda r: ("result", r),
        ),
        gap=20, items="stretch",
    )
