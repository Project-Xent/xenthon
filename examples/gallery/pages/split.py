from dataclasses import dataclass

import xenthon as xt

import common

TEXT = {"none": "(nothing yet)", "save": "Saved", "save_as": "Saved as...", "save_all": "Saved all"}


@dataclass(frozen=True)
class State:
    action: str = "none"


def update(s, msg):
    match msg:
        case "primary":
            return State("save")
        case ("menu", action):
            return State(action)
    return s


def view(s):
    return xt.column(
        common.header("SplitButton", "The left zone fires the default action; the chevron opens a menu of alternatives."),
        common.example("A SplitButton for saving with alternatives.", common.demo(
            xt.split("Save", icon="Save", on_invoke="primary", menu=[
                {"label": "Save as...", "on_invoke": ("menu", "save_as")},
                {"label": "Save all", "on_invoke": ("menu", "save_all")},
            ]),
            f"Last action: {TEXT[s.action]}",
        )),
        gap=20, items="stretch",
    )
