from dataclasses import dataclass, replace

import xenthon as xt

import common

CHOICES = ["(nothing yet)", "Send email", "Open calendar", "Print", "File > New", "File > Open...", "File > Exit",
           "Edit > Undo", "Edit > Redo", "Help > About"]


@dataclass(frozen=True)
class State:
    choice: int = 0
    drop: int = 0
    repeats: int = 0
    wrap: bool = False
    zoom: int = 0
    flyout_open: bool = False
    flyout_events: int = 0


def update(s, msg):
    match msg:
        case ("menu", i):
            return replace(s, choice=i)
        case ("drop", i):
            return replace(s, drop=i)
        case ("wrap", v):
            return replace(s, wrap=v)
        case ("zoom", i):
            return replace(s, zoom=i)
        case ("flyout", v):
            return replace(s, flyout_open=v, flyout_events=s.flyout_events + (1 if v else 0))
        case "flyout_event":
            return replace(s, flyout_events=s.flyout_events + 1)
        case "repeat":
            return replace(s, repeats=s.repeats + 1)
    return s


def item(i, icon="", accel=None):
    full = CHOICES[i]
    label = full.split(" > ", 1)[1] if " > " in full else full
    return xt.menuitem(label, icon=icon, accel=accel, on_invoke=("menu", i))


def entry(i, icon):
    return {"label": CHOICES[i], "icon": icon, "on_invoke": ("drop", i)}


def view_menu(s):
    zooms = [
        xt.menuitem(f"{100 + i * 25}%", menukind="radio", groupname="zoom", checked=s.zoom == i, on_invoke=("zoom", i))
        for i in range(3)
    ]
    return xt.menufly(
        xt.menuitem("Word Wrap", accel="Alt+Z", menukind="toggle", checked=s.wrap, on_invoke=("wrap", not s.wrap)),
        xt.menusep(), *zooms, text="View",
    )


def flyout(s):
    return xt.flyout(
        xt.text("Arbitrary controls inside a Flyout.", fontsize=13),
        xt.button("Dismiss", on_invoke=("flyout", False)),
        open=s.flyout_open, placement="right", overlaymode="on",
        on_opening="flyout_event", on_opened=("flyout", True), on_closing="flyout_event", on_closed=("flyout", False),
    )


def view(s):
    plural = "" if s.repeats == 1 else "s"
    return xt.column(
        common.header("Menus & links", "MenuBar and DropDownButton open flyout menus; RepeatButton fires while held; HyperlinkButton opens a URL."),
        common.example("A MenuBar with File / Edit / Help menus.", common.card(
            xt.menubar(
                xt.menufly(item(4, accel="Ctrl+N"), item(5, accel="Ctrl+O"), xt.menusep(), item(6), text="File"),
                xt.menufly(item(7, "Undo", "Ctrl+Z"), item(8, "Redo", "Ctrl+Y"), text="Edit"),
                view_menu(s),
                xt.menufly(item(9), text="Help"),
            ),
            xt.text(f"Last choice: {CHOICES[s.choice]} | Wrap: {'On' if s.wrap else 'Off'} | Zoom: {100 + s.zoom * 25}%", fontsize=13),
            gap=12, items="stretch",
        )),
        common.example("A DropDownButton with a menu.", common.demo(
            xt.dropdown("Actions", menu=[entry(1, "Mail"), entry(2, "Forward"), xt.sep, entry(3, "Print")]),
            f"Last choice: {CHOICES[s.drop]}",
        )),
        common.example("A custom Flyout with LightDismissOverlayMode and lifecycle events.", common.demo(
            xt.popup(xt.button("Open Flyout"), flyout(s)),
            f"Flyout open: {'yes' if s.flyout_open else 'no'} | Events: {s.flyout_events}",
        )),
        common.example("A RepeatButton keeps firing while pressed.", common.demo(
            xt.row(
                xt.repeat("Click and hold", on_invoke="repeat"),
                xt.repeat("Slow repeat", delay=800, interval=300, on_invoke="repeat"),
                gap=8, items="center",
            ),
            f"Fired {s.repeats} time{plural}",
        )),
        common.example("A HyperlinkButton opens the project page.", common.card(
            xt.link("FluXent on GitHub", url="https://github.com/Project-Xent"),
        )),
        gap=20, items="stretch",
    )
