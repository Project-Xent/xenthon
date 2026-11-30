from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    quantity: float = 1.0


def update(s, msg):
    match msg:
        case ("quantity", v):
            return State(v)
    return s


def view(s):
    return xt.column(
        common.header("NumberBox", "Use a NumberBox for numeric input with spin buttons, wheel, and keyboard support."),
        common.example("A NumberBox with spin buttons (0–100).", common.demo(
            xt.number(min=0, max=100, step=1, value=s.quantity, on_change=lambda v: ("quantity", v)),
            f"Quantity: {s.quantity:.0f}",
        )),
        gap=20, items="stretch",
    )
