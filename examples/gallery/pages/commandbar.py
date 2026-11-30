from dataclasses import dataclass, replace

import xenthon as xt

import common

COMMANDS = ["Add", "Edit", "Share", "Save", "Delete", "Copy", "Cut", "Paste", "Settings", "Print"]


@dataclass(frozen=True)
class State:
    last: int = -1
    open: bool = False
    fav: bool = False
    bold: bool = False


def update(s, msg):
    match msg:
        case ("action", i):
            return replace(s, last=i)
        case ("open", v):
            return replace(s, open=v)
        case ("fav", v):
            return replace(s, fav=v)
        case ("bold", v):
            return replace(s, bold=v)
    return s


def command(i, secondary=False, accel=None):
    return xt.appbarbutton(COMMANDS[i], icon=COMMANDS[i], accel=accel, secondary=secondary, on_invoke=("action", i))


def bar_card(bar, status):
    return common.card(xt.text(status, fontsize=14), bar, gap=12, items="stretch")


def view(s):
    last = f"You clicked: {COMMANDS[s.last]}" if s.last >= 0 else "Click a command."
    labeled = xt.commandbar(
        command(0), command(1), command(2),
        xt.appbarsep(),
        xt.appbartoggle("Favorite", icon="Favorite", checked=s.fav, on_change=lambda v: ("fav", v)),
        command(8, True, "Ctrl+I"),
        command(9, True, "Ctrl+P"),
        open=s.open, on_open=lambda v: ("open", v),
    )
    dynamic = xt.commandbar(
        command(0), command(1), command(2), command(3),
        xt.appbarsep(),
        command(4), command(5), command(6), command(7),
        xt.appbartoggle("Bold", icon="Font", checked=s.bold, secondary=True, on_change=lambda v: ("bold", v)),
        command(8, True, "Ctrl+I"),
        labels="right", dynamic=True,
    )
    minimal = xt.commandbar(command(0), command(1), command(9, True, "Ctrl+P"), mode="minimal")
    return xt.column(
        common.header("CommandBar", "A toolbar for primary commands, with secondary commands in an overflow menu."),
        common.example("Labels show when the bar is open; secondary commands go to the overflow menu.", bar_card(labeled, last)),
        common.example("Labels on the right with dynamic overflow. Narrow the window to move commands into the menu.", bar_card(dynamic, last)),
        common.example("Minimal closed display mode.", bar_card(minimal, last)),
        gap=20, items="stretch",
    )
