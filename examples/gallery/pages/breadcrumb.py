from dataclasses import dataclass, replace

import xenthon as xt

import common

CRUMBS = ["Home", "Documents", "Projects", "FluXent"]
FOLDERS = [f"Folder {i + 1}" for i in range(150)]


@dataclass(frozen=True)
class State:
    clicked: int = -1
    deep: int = -1


def update(s, msg):
    match msg:
        case ("click", i):
            return replace(s, clicked=i)
        case ("deep", i):
            return replace(s, deep=i)
    return s


def crumb_text(items, clicked):
    return f"Clicked: {items[clicked]}" if clicked >= 0 else "Click a crumb to navigate."


def view(s):
    return xt.column(
        common.header("BreadcrumbBar", "Shows the path to the current location. Every crumb posts ItemClicked."),
        common.example("A four-segment breadcrumb.", common.demo(
            xt.breadcrumb(items=CRUMBS, on_click=lambda i: ("click", i)), crumb_text(CRUMBS, s.clicked),
        )),
        common.example("A path with 150 segments. Open the ellipsis to scroll through the hidden folders.", common.demo(
            xt.breadcrumb(w=300, items=FOLDERS, on_click=lambda i: ("deep", i)), crumb_text(FOLDERS, s.deep),
        )),
        gap=20, items="stretch",
    )
