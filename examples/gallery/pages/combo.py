from dataclasses import dataclass, replace

import xenthon as xt

import common

COLORS = ["Blue", "Green", "Red", "Yellow"]
FONTS = [
    "Arial", "Bahnschrift", "Cambria", "Candara", "Comic Sans MS", "Consolas", "Constantia", "Corbel",
    "Courier New", "Ebrima", "Gabriola", "Gadugi", "Georgia", "Impact", "Lucida Console", "MS Gothic",
    "MV Boli", "Marlett", "Segoe Print", "Segoe Script", "Segoe UI", "SimSun", "Sylfaen", "Symbol",
    "Tahoma", "Times New Roman", "Trebuchet MS", "Verdana",
]


@dataclass(frozen=True)
class State:
    color: int = -1
    font: int = -1
    edit: int = -1
    submitted: str = ""


def update(s, msg):
    match msg:
        case ("color", i):
            return replace(s, color=i)
        case ("font", i):
            return replace(s, font=i)
        case ("edit", i):
            return replace(s, edit=i)
        case ("submit", text):
            return replace(s, submitted=text)
    return s


def picked(items, i):
    return f"Selected: {items[i]}" if i >= 0 else "Nothing selected yet"


def view(s):
    if s.edit >= 0:
        edit_out = picked(COLORS, s.edit)
    elif s.submitted:
        edit_out = f"Submitted: {s.submitted}"
    else:
        edit_out = "Nothing submitted yet"
    return xt.column(
        common.header("ComboBox", "Use a ComboBox to let the user pick one item from a drop-down list."),
        common.example("A ComboBox with items defined inline.", common.demo(
            xt.combo("Pick a color", items=COLORS, sel=s.color, on_select=lambda i: ("color", i)), picked(COLORS, s.color),
        )),
        common.example("A ComboBox with a long scrolling list.", common.demo(
            xt.combo("Pick a font", items=FONTS, sel=s.font, on_select=lambda i: ("font", i)), picked(FONTS, s.font),
        )),
        common.example("An editable ComboBox: type to highlight a match, press Enter to submit any text.", common.demo(
            xt.combo("Type or pick a color", items=COLORS, sel=s.edit, editable=True,
                     on_select=lambda i: ("edit", i), on_submit=lambda t: ("submit", t)),
            edit_out,
        )),
        gap=20, items="stretch",
    )
