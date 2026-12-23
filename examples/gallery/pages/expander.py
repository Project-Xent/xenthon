from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    expanded: bool = False
    checked: bool = False
    expanded_up: bool = False
    expanding: int = 0
    collapsed: int = 0


def update(s, msg):
    match msg:
        case ("expand", b):
            return replace(s, expanded=b)
        case ("check", b):
            return replace(s, checked=b)
        case ("expand_up", b):
            return replace(s, expanded_up=b)
        case "expanding":
            return replace(s, expanding=s.expanding + 1)
        case "collapsed":
            return replace(s, collapsed=s.collapsed + 1)
    return s


def view(s):
    return xt.column(
        common.header("Expander", "An Expander shows a header and reveals a content region when toggled."),
        common.example("An Expander with interactive content.", xt.expander(
            "This Expander is bound to the model",
            xt.text("Anything can live in here — it is a normal container."),
            xt.checkbox("A checkbox inside the Expander", checked=s.checked, on_change=lambda b: ("check", b)),
            expanded=s.expanded, on_toggle=lambda b: ("expand", b),
        )),
        common.example("ExpandDirectionUp with separate Expanding / Collapsed events.", common.demo(
            xt.expander(
                "Expands upward above the header", xt.text("Upward content panel above the header."),
                expanded=s.expanded_up, direction="up", on_toggle=lambda b: ("expand_up", b),
                on_expanding="expanding", on_collapsed="collapsed",
            ), f"Expanding: {s.expanding} | Collapsed: {s.collapsed}",
        )),
        gap=20, items="stretch",
    )
