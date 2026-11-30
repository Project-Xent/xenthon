from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    open: bool = False
    actions: int = 0
    reason: int = -1


def update(s, msg):
    match msg:
        case "toggle":
            return replace(s, open=not s.open)
        case "action":
            return replace(s, actions=s.actions + 1)
        case ("close", r):
            return replace(s, open=False, reason=r)
    return s


def view(s):
    return xt.column(
        common.header("TeachingTip", "A lightweight teaching surface with subtitle, action, and close affordances."),
        common.example("Untargeted tip toggled from the model.", common.demo(
            xt.button("Hide tip" if s.open else "Show tip", on_invoke="toggle"),
            "Tip is open." if s.open else "Tip is closed.",
        )),
        xt.teachtip(
            "Welcome to FluXent",
            open=s.open, subtitle="Explore the WinUI 3 control gallery.", icon="Lightbulb", action="Got it",
            actionaccent=True, untargeted=True, on_invoke="action", on_close=lambda r: ("close", r),
        ),
        common.example("Tip events.", common.card(
            xt.text(f"Action clicks: {s.actions}. Last close reason: {s.reason}.", fontsize=13),
        )),
        gap=20, items="stretch",
    )
