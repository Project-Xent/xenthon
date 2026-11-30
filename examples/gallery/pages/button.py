from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    clicks: int = 0
    disabled: bool = False


def update(s, msg):
    match msg:
        case "click":
            return State(s.clicks + 1, s.disabled)
        case ("disable", v):
            return State(s.clicks, v)
    return s


def view(s):
    plural = "" if s.clicks == 1 else "s"
    return xt.column(
        common.header("Button", "The Button control provides a Click event to respond to user input. It posts a message; nothing calls back into your code."),
        common.example("A simple Button with text content.", common.demo([
            xt.button("Standard button", on_invoke="click", enabled=not s.disabled),
            xt.checkbox("Disable button", checked=s.disabled, on_change=lambda v: ("disable", v)),
        ], f"Clicked {s.clicks} time{plural}")),
        common.example("Built-in styles applied to Button.", common.card(
            xt.row(
                xt.button("Accent style button", style="accent"),
                xt.button("Standard style button"),
                xt.button("Subtle style button", style="subtle"),
                xt.button("Text style button", style="text"),
                gap=8, items="center", wrap="wrap",
            ),
        )),
        common.example("A Button with graphical content.", common.card(
            xt.row(
                xt.button("Save", icon="Save"),
                xt.button("Share", icon="Share"),
                xt.iconbutton(icon="Mail", a11y=xt.A11y(name="Mail")),
                gap=8, items="center", wrap="wrap",
            ),
        )),
        gap=20, items="stretch",
    )
