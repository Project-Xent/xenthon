from dataclasses import dataclass

import xenthon as xt

import common

OPTIONS = ["Option 1", "Option 2", "Option 3"]


@dataclass(frozen=True)
class State:
    picked: int = 0


def update(s, msg):
    match msg:
        case ("pick", i, True):
            return State(i)
    return s


def view(s):
    radios = [xt.radio(label, checked=s.picked == i, on_change=lambda v, i=i: ("pick", i, v)) for i, label in enumerate(OPTIONS)]
    return xt.column(
        common.header("RadioButton", "RadioButtons present a set of mutually exclusive options — the model holds the index."),
        common.example("A group of RadioButtons.", common.demo(
            xt.column(*radios, gap=8),
            f"You selected {OPTIONS[s.picked]}",
        )),
        gap=20, items="stretch",
    )
