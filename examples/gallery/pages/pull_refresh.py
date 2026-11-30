from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    busy: bool = False
    count: int = 0


def update(s, msg):
    match msg:
        case ("refresh", _):
            return State(True, s.count + 1)
        case "done":
            return State(False, s.count)
    return s


def view(s):
    return xt.column(
        common.header("PullToRefresh", "A RefreshContainer wrapping scrollable content. Pull from the top edge to refresh."),
        common.example("List inside a top-edge pull container.", xt.column(
            xt.refresh(
                xt.list(grow=1, itemh=40, virtual=xt.items(40, lambda i: xt.text(f"Row {i}"))),
                h=360, refreshing=s.busy, on_refresh=lambda i: ("refresh", i),
            ),
            xt.text(f"Refresh count: {s.count}. {'Refreshing…' if s.busy else 'Idle'}", fontsize=13),
            xt.button("End refresh", on_invoke="done", enabled=s.busy),
            gap=12, items="stretch",
        )),
        gap=20, items="stretch",
    )
