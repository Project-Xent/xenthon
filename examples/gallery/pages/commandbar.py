from dataclasses import dataclass, replace

import xenthon as xt

import common

COMMANDS = ["Add", "Edit", "Share", "Save", "Delete", "Copy", "Cut", "Paste", "Settings", "Print"]
SHARE_TARGETS = [("Email", "Mail"), ("Copy link", "Link"), ("Nearby share", "Share")]
OVERFLOW = {
    xt.DynamicOverflowAction.ADDING: "AddingToOverflow",
    xt.DynamicOverflowAction.REMOVING: "RemovingFromOverflow",
}


@dataclass(frozen=True)
class State:
    last: int = -1
    open: bool = False
    fav: bool = False
    bold: bool = False
    stage: str = "Closed"
    stages: int = 0
    overflow: int = -1
    overflows: int = 0
    share: int = -1
    filter: str = ""


def update(s, msg):
    match msg:
        case ("action", i):
            return replace(s, last=i)
        case ("open", v):
            return replace(s, open=v)
        case ("fav", v):
            return replace(s, fav=v)
        case ("bold", v):
            return replace(s, bold=v)
        case ("stage", name):
            return replace(s, stage=name, stages=s.stages + 1)
        case ("overflow", action):
            return replace(s, overflow=action, overflows=s.overflows + 1)
        case ("share", i):
            return replace(s, share=i)
        case ("filter", text):
            return replace(s, filter=text)
    return s


def command(i, secondary=False, accel=None):
    return xt.appbarbutton(COMMANDS[i], icon=COMMANDS[i], accel=accel, secondary=secondary, on_invoke=("action", i))


def share_button():
    menu = [{"label": label, "icon": icon, "on_invoke": ("share", i)} for i, (label, icon) in enumerate(SHARE_TARGETS)]
    return xt.appbarbutton("Share", icon="Share", menu=menu, on_invoke=("action", 2))


def bar_status(s):
    cmd = COMMANDS[s.last] if s.last >= 0 else "none"
    share = SHARE_TARGETS[s.share][0] if s.share >= 0 else "none"
    return f"Cmd: {cmd} | Share flyout: {share} | Filter: {s.filter or 'empty'} | Stage: {s.stage} ({s.stages})"


def bar_card(bar, status):
    return common.card(xt.text(status, fontsize=13), bar, gap=12, items="stretch")


def view(s):
    overflow = f"DynamicOverflowItemsChanging: {OVERFLOW.get(s.overflow, 'none')} ({s.overflows})"
    labeled = xt.commandbar(
        xt.text("Now editing: roadmap.docx", fontsize=13, fontweight="semi_bold", ml=8, mr=12),
        xt.appbarelement(
            xt.textbox("Quick filter...", w=136, text=s.filter, on_change=lambda t: ("filter", t)),
            padding=(4, 8, 4, 0),
        ),
        command(0), command(1), share_button(),
        xt.appbarsep(),
        xt.appbartoggle("Favorite", icon="Favorite", checked=s.fav, on_change=lambda v: ("fav", v)),
        command(8, True, "Ctrl+I"),
        command(9, True, "Ctrl+P"),
        open=s.open, on_open=lambda v: ("open", v),
        on_opening=("stage", "Opening"), on_opened=("stage", "Opened"),
        on_closing=("stage", "Closing"), on_closed=("stage", "Closed"),
    )
    dynamic = xt.commandbar(
        xt.text("Toolbar", fontsize=13, ml=8, mr=12),
        command(0), command(1), command(2), command(3),
        xt.appbarsep(),
        command(4), command(5), command(6), command(7),
        xt.appbartoggle("Bold", icon="Font", checked=s.bold, secondary=True, on_change=lambda v: ("bold", v)),
        command(8, True, "Ctrl+I"),
        labels="right", dynamic=True, on_overflowchanging=lambda a: ("overflow", a),
    )
    minimal = xt.commandbar(command(0), command(1), command(9, True, "Ctrl+P"), mode="minimal")
    return xt.column(
        common.header("CommandBar", "A toolbar for primary commands, with secondary commands in an overflow menu."),
        common.example("Custom left Content, AppBarElementContainer (TextBox), AppBarButton Menu (Share), Opening/Closing.", bar_card(labeled, bar_status(s))),
        common.example("Labels on the right with dynamic overflow and DynamicOverflowItemsChanging.", bar_card(dynamic, overflow)),
        common.example("Minimal closed display mode.", bar_card(minimal, bar_status(s))),
        gap=20, items="stretch",
    )
