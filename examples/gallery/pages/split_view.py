from dataclasses import dataclass, replace

import xenthon as xt

import common

MODES = ["Inline", "CompactInline", "Overlay", "CompactOverlay"]
NAV = ["People", "Globe", "Message", "Mail"]


@dataclass(frozen=True)
class State:
    open: bool = True
    mode: int = 0
    right: bool = False
    open_len: float = 256.0
    compact_len: float = 48.0
    nav: int = -1
    scrim: bool = False
    events: int = 0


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
        case ("open_len", v):
            return replace(s, open_len=v)
        case ("compact_len", v):
            return replace(s, compact_len=v)
        case ("nav", i):
            return replace(s, nav=i)
        case ("scrim", b):
            return replace(s, scrim=b)
        case "event":
            return replace(s, events=s.events + 1)
    return s


def nav_row(right, i):
    icon = xt.fonticon(NAV[i])
    if right:
        return xt.row(xt.text(NAV[i], grow=1), icon, gap=24, items="center", pr=2)
    return xt.row(icon, xt.text(NAV[i]), gap=24, items="center", pl=2)


def pane(s):
    return xt.column(
        xt.text("PANE CONTENT", fontsize=14, fontweight="semi_bold", ml=60),
        xt.list(
            grow=1, itemh=40, sel=s.nav, on_select=lambda i: ("nav", i),
            virtual=xt.items(len(NAV), lambda i: nav_row(s.right, i)),
        ),
        gap=12, fill=True, items="stretch", pt=12,
    )


def content(s):
    label = f"{NAV[s.nav]} Page" if s.nav >= 0 else ""
    return xt.column(
        xt.text("SPLITVIEW CONTENT", fontsize=14, fontweight="semi_bold"),
        xt.text(label, fontsize=14),
        gap=12, pl=12, pt=12,
    )


def option(header, control):
    return xt.column(xt.text(header, fontsize=14), control, gap=4)


def options(s):
    return xt.column(
        xt.button("IsPaneOpen", style="accent" if s.open else "standard", on_invoke="toggle"),
        xt.toggleswitch(checked=s.right, header="Placement", oncontent="Right", offcontent="Left",
                        on_change=lambda b: ("place", b)),
        option("DisplayMode", xt.combo("", w=196, items=MODES, sel=s.mode, on_select=lambda m: ("mode", m))),
        option("OpenPaneLength", xt.slider(
            w=196, min=128, max=500, value=s.open_len, step=8, on_change=lambda v: ("open_len", v))),
        option("CompactPaneLength", xt.slider(
            w=196, min=24, max=128, value=s.compact_len, step=8, on_change=lambda v: ("compact_len", v))),
        xt.checkbox("LightDismissOverlayMode: On", checked=s.scrim, on_change=lambda b: ("scrim", b)),
        xt.text(f"Pane events: {s.events}", fontsize=13),
        gap=12, items="start",
    )


def view(s):
    return xt.column(
        common.header("SplitView", "A collapsible side pane beside main content: Inline and CompactInline push the content; Overlay and CompactOverlay float the pane over it."),
        common.example("A basic SplitView.", xt.row(
            xt.splitview(
                xt.splitbody(content(s)), xt.splitpane(pane(s)),
                w=400, h=300, open=s.open, on_open=lambda b: ("open", b),
                display=xt.SplitViewDisplayMode(s.mode),
                placement="right" if s.right else "left",
                openlen=s.open_len, compactlen=s.compact_len,
                overlaymode="on" if s.scrim else "auto",
                on_opening="event", on_opened="event", on_closing="event", on_closed="event",
            ),
            options(s),
            gap=24, wrap="wrap",
        )),
        gap=20, items="stretch",
    )
