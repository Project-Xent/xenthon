from dataclasses import dataclass

import xenthon as xt

import common

TITLES = ["Informational", "Success", "Warning", "Error"]
SEVERITIES = ["informational", "success", "warning", "error"]


@dataclass(frozen=True)
class State:
    open: tuple = (True, True, True, True)


def update(s, msg):
    match msg:
        case ("close", i):
            return State(tuple(False if n == i else v for n, v in enumerate(s.open)))
        case "reset":
            return State()
    return s


def bar(s, i):
    if not s.open[i]:
        return None
    return xt.infobar(
        TITLES[i], key=i, message="Essential app message; closable like the real control.",
        severity=SEVERITIES[i], closable=True, on_close=("close", i),
    )


def view(s):
    return xt.column(
        common.header("InfoBar", "Use an InfoBar for essential status messages. Closing one just flips a model flag."),
        common.example("One bar per severity; close them, then restore.", xt.column(
            xt.column(*[bar(s, i) for i in range(4)], gap=8, items="stretch"),
            xt.button("Restore all info bars", alignself="start", on_invoke="reset"),
            gap=8, items="stretch",
        )),
        gap=20, items="stretch",
    )
