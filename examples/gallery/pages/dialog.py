from dataclasses import dataclass, replace

import xenthon as xt

import common

RESULTS = ["Cancelled", "Deleted", "Archived"]


@dataclass(frozen=True)
class State:
    open: bool = False
    result: int = -1
    primary: bool = True
    full: bool = False
    lock: bool = False
    closings: int = 0


def update(s, msg):
    match msg:
        case "open":
            return replace(s, open=True)
        case ("result", r):
            return replace(s, open=False, result=r)
        case ("primary", v):
            return replace(s, primary=v)
        case ("full", v):
            return replace(s, full=v)
        case ("lock", v):
            return replace(s, lock=v)
        case "closing":
            return replace(s, closings=s.closings + 1)
    return s


def lock_box(s):
    return xt.checkbox("Cancel Closing event", checked=s.lock, on_change=lambda v: ("lock", v))


def view(s):
    result = RESULTS[s.result] if 0 <= s.result <= 2 else "(none yet)"
    return xt.column(
        common.header("ContentDialog", "A modal dialog controlled by the model: open while a flag is true."),
        common.example("A dialog with Delete / Cancel buttons, enabled toggles, FullSizeDesired, and cancellable Closing.", common.demo(
            xt.column(
                xt.button("Show dialog", on_invoke="open"),
                xt.checkbox("IsPrimaryButtonEnabled", checked=s.primary, on_change=lambda v: ("primary", v)),
                xt.checkbox("FullSizeDesired", checked=s.full, on_change=lambda v: ("full", v)),
                lock_box(s),
                gap=8,
            ), f"Last result: {result} | Closing events: {s.closings}",
        )),
        xt.dialog(
            "Delete file?",
            xt.text("This file will be permanently removed. This cannot be undone.", fontsize=14),
            lock_box(s),
            open=s.open, primary="Delete", secondary="Archive", close="Cancel", default_button="close",
            primary_enabled=s.primary, full_size=s.full, closable=not s.lock,
            on_closing="closing", on_close=lambda r: ("result", r),
        ),
        gap=20, items="stretch",
    )
