from dataclasses import dataclass, replace

import xenthon as xt

import common

SETTINGS_INDEX = -2
HOME_INDEX = 1

K = xt.NavKind
M = xt.NavPaneMode

MODE_NAMES = ["LeftCompact", "LeftMinimal", "Top", "Left", "Auto"]
MODE_VALUES = [M.LEFT_COMPACT, M.LEFT_MINIMAL, M.TOP, M.LEFT, M.AUTO]

DEMO_ITEMS = [
    (K.HEADER, None, "Tools"),
    (K.ITEM, "Home", "Home"),
    (K.ITEM, "Folder", "Documents"),
    (K.ITEM, "Favorite", "Favorites"),
    (K.FOOTER_HEADER, None, "Info"),
    (K.FOOTER, "Help", "Help"),
]

SUGGESTIONS = ["Documents", "Favorites"]


@dataclass(frozen=True)
class State:
    sel: int = HOME_INDEX
    hide_settings: bool = False
    mode: int = 0
    hide_header: bool = False


def update(s, msg):
    match msg:
        case ("select", i):
            return replace(s, sel=i)
        case "back":
            return replace(s, sel=HOME_INDEX)
        case ("hide_settings", v):
            return replace(s, hide_settings=v)
        case ("mode", i):
            return replace(s, mode=i) if 0 <= i < len(MODE_VALUES) else s
        case "pick_settings":
            return replace(s, sel=SETTINGS_INDEX)
        case ("hide_header", v):
            return replace(s, hide_header=v)
    return s


def title(sel):
    if sel == SETTINGS_INDEX:
        return "Settings"
    if 0 <= sel < len(DEMO_ITEMS):
        return DEMO_ITEMS[sel][2] or ""
    return "None"


def options(s):
    return xt.row(
        xt.combo("Pane display mode", items=MODE_NAMES, sel=s.mode, on_select=lambda i: ("mode", i)),
        xt.checkbox("Hide Settings", checked=s.hide_settings, on_change=lambda v: ("hide_settings", v)),
        xt.button("Select Settings", on_invoke="pick_settings"),
        xt.checkbox("Hide page header outside Minimal", checked=s.hide_header, on_change=lambda v: ("hide_header", v)),
        gap=12, items="center", wrap="wrap",
    )


def pane_header():
    return xt.navslot(
        xt.row(xt.text("Menu", fontsize=14, textwrap=False), h=48, items="center"),
        slot="header",
    )


def preview(s):
    mode = MODE_VALUES[s.mode]
    return xt.nav(
        pane_header() if mode == M.TOP else None,
        xt.navslot(xt.suggest("Find a page", items=SUGGESTIONS, icon="Search"), slot="search"),
        xt.navslot(xt.text("Page header", fontsize=28, fontweight="semi_bold", margin=(16, 8, 16, 0)), slot="page_header"),
        xt.navslot(xt.text("Navigation preview", fontsize=12, margin=(8, 6, 8, 6)), slot="content_overlay"),
        xt.column(xt.text(f"Selected: {title(s.sel)}", fontsize=14), padding=(16, 12, 16, 12)),
        h=440, items=DEMO_ITEMS, sel=s.sel, display=mode, pane_title="Navigation",
        settings_visible=not s.hide_settings, always_show_header=not s.hide_header,
        back_enabled=s.sel != HOME_INDEX, on_backrequested="back", on_select=lambda i: ("select", i),
    )


def view(s):
    return xt.column(
        common.header("NavigationView", "Try the pane modes, Back, and the built-in Settings item."),
        options(s),
        preview(s),
        gap=16, items="stretch",
    )
