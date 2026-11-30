from dataclasses import dataclass, replace

import xenthon as xt

import common

MODES = ["Inline", "CompactInline", "Overlay", "CompactOverlay"]


@dataclass(frozen=True)
class State:
    open: bool = False
    mode: int = 0
    right: bool = False


def update(s, msg):
    match msg:
        case "toggle":
            return replace(s, open=not s.open)
        case ("open", b):
            return replace(s, open=b)
        case ("mode", m):
            return replace(s, mode=m)
        case ("place", b):
            return replace(s, right=b)
    return s


def pane_item(icon, label):
    return xt.row(
        xt.row(xt.fonticon(icon, fontsize=16), w=48, items="center", justify="center"),
        xt.text(label),
        h=40, items="center",
    )


def view(s):
    pane = xt.column(
        pane_item("Home", "Home"),
        pane_item("Folder", "Documents"),
        pane_item("Camera", "Pictures"),
        pane_item("Settings", "Settings"),
        gap=4, items="stretch", py=8,
    )
    content = xt.column(
        xt.button("☰ Toggle pane", on_invoke="toggle"),
        xt.text("Main content area", fontsize=20, fontweight="semi_bold"),
        xt.text("The pane is open." if s.open else "The pane is collapsed.", fontsize=13),
        gap=12, items="start", p=16,
    )
    return xt.column(
        common.header("SplitView", "A collapsible side pane beside main content: Inline and CompactInline push the content; Overlay and CompactOverlay float the pane over it."),
        xt.row(
            xt.combo("Display mode", items=MODES, sel=s.mode, on_select=lambda m: ("mode", m)),
            xt.checkbox("Pane on right", checked=s.right, on_change=lambda b: ("place", b)),
            gap=12, items="center", wrap="wrap",
        ),
        xt.splitview(
            xt.splitbody(content), xt.splitpane(pane),
            h=320, open=s.open, on_open=lambda b: ("open", b),
            display=xt.SplitViewDisplayMode(s.mode),
            placement="right" if s.right else "left",
        ),
        gap=20, items="stretch",
    )
