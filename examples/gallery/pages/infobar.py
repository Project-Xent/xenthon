from dataclasses import dataclass, replace

import xenthon as xt

import common

TITLES = ["Informational", "Success", "Warning", "Error"]
SEVERITIES = ["informational", "success", "warning", "error"]


@dataclass(frozen=True)
class State:
    open: tuple = (True, True, True, True)
    sync_closed: bool = False
    icon: bool = True
    actions: int = 0


def update(s, msg):
    match msg:
        case ("close", i):
            return replace(s, open=tuple(False if n == i else v for n, v in enumerate(s.open)))
        case "reset":
            return replace(s, open=(True, True, True, True))
        case "sync_toggle":
            return replace(s, sync_closed=not s.sync_closed)
        case ("icon", v):
            return replace(s, icon=v)
        case "action":
            return replace(s, actions=s.actions + 1)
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
        common.example("Controlled Closed, ActionText, custom Icon, HideIcon, and custom Content.", xt.column(
            xt.row(
                xt.button("Open InfoBar" if s.sync_closed else "Close InfoBar", on_invoke="sync_toggle"),
                xt.checkbox("IsIconVisible", checked=s.icon, on_change=lambda v: ("icon", v)),
                xt.text(f"Action clicks: {s.actions}", fontsize=13),
                gap=12, items="center",
            ),
            xt.infobar(
                "Syncing", xt.progress(value=65, max=100),
                message="Background workspace sync in progress.", severity="informational", closable=True,
                open=not s.sync_closed, iconvisible=s.icon, icon="Sync", action="Retry",
                on_invoke="action", on_close="sync_toggle",
            ),
            gap=8, items="stretch",
        )),
        gap=20, items="stretch",
    )
