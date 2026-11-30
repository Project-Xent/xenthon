from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    pass


def update(s, msg):
    return s


def view(s):
    return xt.column(
        common.header("ToolTip", "Give any element a `tip`; it shows after a short hover."),
        common.example("A Button with a ToolTip.", common.card(
            xt.row(
                xt.button("Hover me", tip="A simple ToolTip on a Button"),
                xt.iconbutton(icon="Save", tip="Icon-only buttons especially need one", a11y=xt.A11y(name="Save")),
                gap=8, items="center", wrap="wrap",
            ),
        )),
        gap=20, items="stretch",
    )
