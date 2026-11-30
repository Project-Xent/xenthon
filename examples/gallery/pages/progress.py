from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    value: float = 60.0
    indeterminate: bool = False


def update(s, msg):
    match msg:
        case ("value", v):
            return replace(s, value=v)
        case ("indeterminate", v):
            return replace(s, indeterminate=v)
    return s


def bar(**opts):
    return xt.progress(**{"w": 400, **opts})


def view(s):
    return xt.column(
        common.header("Progress", "ProgressBar and ProgressRing show determinate progress or indeterminate activity."),
        common.example("Bar and ring bound to the same slider.", common.card(
            xt.row(
                xt.slider(w=300, value=s.value, on_change=lambda v: ("value", v)),
                xt.text(f"{s.value:.0f}%"),
                xt.checkbox("Indeterminate", checked=s.indeterminate, on_change=lambda v: ("indeterminate", v)),
                gap=16, items="center", justify="space_between", fill=True, wrap="wrap",
            ),
            xt.progress(value=s.value, indeterminate=s.indeterminate),
            xt.progressring(value=s.value, indeterminate=s.indeterminate),
            gap=16, items="stretch",
        )),
        common.example("ProgressBar can be paused or show an error, determinate or not.", common.card(
            bar(value=s.value),
            bar(value=s.value, state="paused"),
            bar(value=s.value, state="error"),
            bar(indeterminate=True, state="paused"),
            bar(indeterminate=True, state="error"),
            gap=16, items="stretch",
        )),
        gap=20, items="stretch",
    )
