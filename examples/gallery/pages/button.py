from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    clicks: int = 0
    presses: int = 0
    hovers: int = 0
    disabled: bool = False


def update(s, msg):
    match msg:
        case "click":
            return replace(s, clicks=s.clicks + 1)
        case "press":
            return replace(s, presses=s.presses + 1)
        case "hover":
            return replace(s, hovers=s.hovers + 1)
        case ("disable", v):
            return replace(s, disabled=v)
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
        common.example("ClickMode Press / Hover.", common.demo([
            xt.button("Press mode", clickmode="press", on_invoke="press"),
            xt.button("Hover mode", clickmode="hover", on_invoke="hover"),
        ], f"Press: {s.presses} | Hover: {s.hovers}")),
        gap=20, items="stretch",
    )
