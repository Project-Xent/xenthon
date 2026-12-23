from dataclasses import dataclass, replace

import xenthon as xt

import common

OPTIONS = ["Option 1", "Option 2", "Option 3"]


@dataclass(frozen=True)
class State:
    picked: int = 0
    groups: tuple = (0, 0)


def update(s, msg):
    match msg:
        case ("pick", i, True):
            return replace(s, picked=i)
        case ("group", group, i, True):
            return replace(s, groups=tuple(i if g == group else v for g, v in enumerate(s.groups)))
    return s


def grouped(s, group, i):
    name = "AB"[group]
    return xt.radio(f"Group {name} - {i + 1}", groupname=name, checked=s.groups[group] == i,
                    on_change=lambda v: ("group", group, i, v))


def view(s):
    radios = [xt.radio(label, checked=s.picked == i, on_change=lambda v, i=i: ("pick", i, v)) for i, label in enumerate(OPTIONS)]
    return xt.column(
        common.header("RadioButton", "RadioButtons present a set of mutually exclusive options — the model holds the index."),
        common.example("A group of RadioButtons.", common.demo(
            xt.column(*radios, gap=8),
            f"You selected {OPTIONS[s.picked]}",
        )),
        common.example("Two groups via GroupName in one panel.", common.demo(
            xt.column(*[grouped(s, group, i) for group in range(2) for i in range(2)], gap=8),
            f"A: {s.groups[0]}, B: {s.groups[1]}",
        )),
        gap=20, items="stretch",
    )
