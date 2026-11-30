from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    value: int = 5


def update(s, msg):
    match msg:
        case ("delta", d):
            return State(max(0, s.value + d))
    return s


def view(s):
    return xt.column(
        common.header("InfoBadge", "InfoBadges are non-intrusive notification indicators: dot, number, or icon."),
        common.example("Dot, numeric, and icon badges sharing one counter.", common.demo(
            xt.row(
                xt.badge(),
                xt.badge(badgemode="number", value=s.value),
                xt.badge(badgemode="icon", icon="Mail"),
                xt.iconbutton(icon="Add", on_invoke=("delta", 1), a11y=xt.A11y(name="Add")),
                xt.iconbutton(icon="Minus", on_invoke=("delta", -1), a11y=xt.A11y(name="Minus")),
                gap=24, items="center", wrap="wrap",
            ),
            f"Badge value: {s.value}",
        )),
        gap=20, items="stretch",
    )
