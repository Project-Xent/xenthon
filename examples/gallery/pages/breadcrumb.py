from dataclasses import dataclass

import xenthon as xt

import common

CRUMBS = ["Home", "Documents", "Projects", "FluXent"]
FOLDERS = [f"Folder {i + 1}" for i in range(150)]


@dataclass(frozen=True)
class State:
    clicked: int = -1


def update(s, msg):
    match msg:
        case ("click", i):
            return State(i)
    return s


def view(s):
    click = lambda i: ("click", i)
    status = f"Last clicked segment: {s.clicked + 1}" if s.clicked >= 0 else "Click a crumb to navigate."
    return xt.column(
        common.header("BreadcrumbBar", "Shows the path to the current location. Every crumb posts ItemClicked."),
        common.example("A four-segment breadcrumb.", common.demo(xt.breadcrumb(items=CRUMBS, on_click=click))),
        common.example("A path with 150 segments. Open the ellipsis to scroll through the hidden folders.", common.demo(
            xt.breadcrumb(w=300, items=FOLDERS, on_click=click),
        )),
        xt.text(status, fontsize=13),
        gap=20, items="stretch",
    )
