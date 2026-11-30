from dataclasses import dataclass, replace

import xenthon as xt

import common

CHOICES = ["(nothing yet)", "Send email", "Open calendar", "Print", "File > New", "File > Open...", "File > Exit",
           "Edit > Undo", "Edit > Redo", "Help > About"]


@dataclass(frozen=True)
class State:
    choice: int = 0
    repeats: int = 0


def update(s, msg):
    match msg:
        case ("menu", i):
            return replace(s, choice=i)
        case "repeat":
            return replace(s, repeats=s.repeats + 1)
    return s


def item(i, icon=""):
    full = CHOICES[i]
    label = full.split(" > ", 1)[1] if " > " in full else full
    return xt.menuitem(label, icon=icon, on_invoke=("menu", i))


def entry(i, icon):
    return {"label": CHOICES[i], "icon": icon, "on_invoke": ("menu", i)}


def view(s):
    plural = "" if s.repeats == 1 else "s"
    return xt.column(
        common.header("Menus & links", "MenuBar and DropDownButton open flyout menus; RepeatButton fires while held; HyperlinkButton opens a URL."),
        common.example("A MenuBar with File / Edit / Help menus.", common.card(
            xt.menubar(
                xt.menufly(item(4), item(5), xt.menuitem(), item(6), text="File"),
                xt.menufly(item(7, "Undo"), item(8, "Redo"), text="Edit"),
                xt.menufly(item(9), text="Help"),
            ),
            items="stretch",
        )),
        common.example("A DropDownButton with a menu.", common.demo(
            xt.dropdown("Actions", menu=[entry(1, "Mail"), entry(2, "Forward"), xt.sep, entry(3, "Print")]),
            f"Last choice: {CHOICES[s.choice]}",
        )),
        common.example("A RepeatButton keeps firing while pressed.", common.demo(
            xt.repeat("Click and hold", on_invoke="repeat"),
            f"Fired {s.repeats} time{plural}",
        )),
        common.example("A HyperlinkButton opens the project page.", common.card(
            xt.link("FluXent on GitHub", url="https://github.com/Project-Xent"),
        )),
        gap=20, items="stretch",
    )
