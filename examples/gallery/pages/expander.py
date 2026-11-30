from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    expanded: bool = False
    checked: bool = False


def update(s, msg):
    match msg:
        case ("expand", b):
            return State(b, s.checked)
        case ("check", b):
            return State(s.expanded, b)
    return s


def view(s):
    return xt.column(
        common.header("Expander", "An Expander shows a header and reveals a content region when toggled."),
        common.example("An Expander with interactive content.", xt.expander(
            "This Expander is bound to the model",
            xt.text("Anything can live in here — it is a normal container."),
            xt.checkbox("Even this checkbox from the CheckBox page", checked=s.checked, on_change=lambda b: ("check", b)),
            expanded=s.expanded, on_toggle=lambda b: ("expand", b),
        )),
        gap=20, items="stretch",
    )
