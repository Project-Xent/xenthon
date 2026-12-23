from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    events: int = 0


def update(s, msg):
    return State(s.events + 1) if msg == "tip" else s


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
        common.example("ToolTip with custom Placement, Offset, TargetID, and Opened/Closed events.", common.demo(
            xt.row(
                xt.popup(xt.button("Hover (points to target)"), xt.tooltip(
                    text="Below the pointer, or below [Anchor] on keyboard focus",
                    placement="bottom", offsetx=12, offsety=6, targetid="tip-anchor", on_opened="tip", on_closed="tip",
                )),
                xt.text("[Anchor]", fontweight="semi_bold", a11y=xt.A11y(id="tip-anchor")),
                gap=12, items="center",
            ), f"Opened/Closed events: {s.events}",
        )),
        gap=20, items="stretch",
    )
