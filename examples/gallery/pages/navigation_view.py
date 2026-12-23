from dataclasses import dataclass, replace

import xenthon as xt

import common

SETTINGS_INDEX = -2

K = xt.NavKind
M = xt.NavPaneMode

MODE_NAMES = ["LeftCompact", "LeftMinimal", "Top", "Left", "Auto"]
MODE_VALUES = [M.LEFT_COMPACT, M.LEFT_MINIMAL, M.TOP, M.LEFT, M.AUTO]
DISPLAY_NAMES = {
    xt.NavDisplayMode.MINIMAL: "Minimal", xt.NavDisplayMode.COMPACT: "Compact", xt.NavDisplayMode.EXPANDED: "Expanded",
}
PAGES = ["None", "Home", "Documents", "Specs", "Drafts", "Favorites", "Help", "Settings"]
SUGGESTIONS = ["Documents", "Favorites"]

DOC_CHILDREN = (
    ("Specs", xt.NavItem(K.CHILD, "Document", "Specs")),
    ("Drafts", xt.NavItem(K.CHILD, "Edit", "Drafts")),
)


@dataclass(frozen=True)
class Visit:
    page: str
    transition: int


@dataclass(frozen=True)
class State:
    history: tuple = (Visit("Home", xt.NavTransitionKind.SUPPRESS),)
    at: int = 0
    went_back: bool = False
    mode: int = 0
    display: int = xt.NavDisplayMode.COMPACT
    pane_events: int = 0
    docs_loaded: bool = False
    docs_expanded: bool = False
    hide_settings: bool = False
    hide_header: bool = False
    hide_toggle: bool = False
    narrow_pane: bool = False
    follow_focus: bool = False


def entries(s):
    return (
        ("None", xt.NavItem(K.HEADER, None, "Tools")),
        ("Home", xt.NavItem(K.ITEM, "Home", "Home")),
        ("Documents", xt.NavItem(K.ITEM, "Folder", "Documents", s.docs_expanded, not s.docs_loaded)),
        *(DOC_CHILDREN if s.docs_loaded else ()),
        ("Favorites", xt.NavItem(K.ITEM, "Favorite", "Favorites", badge=xt.NavBadge(xt.BadgeMode.NUMBER, 3))),
        ("None", xt.NavItem(K.FOOTER_HEADER, None, "Info")),
        ("Help", xt.NavItem(K.FOOTER, "Help", "Help", badge=xt.NavBadge(xt.BadgeMode.DOT))),
    )


def index_of(s, page):
    if page == "Settings":
        return SETTINGS_INDEX
    return next((i for i, (name, _) in enumerate(entries(s)) if name == page), -1)


def page_at(s, index):
    if index == SETTINGS_INDEX:
        return "Settings"
    items = entries(s)
    return items[index][0] if 0 <= index < len(items) else "None"


def navigate(s, page):
    current = s.history[s.at].page
    if page in ("None", current):
        return s
    transition = xt.nav_transition(index_of(s, current), index_of(s, page), MODE_VALUES[s.mode])
    return replace(s, history=s.history[:s.at + 1] + (Visit(page, transition),), at=s.at + 1, went_back=False)


def step(s, delta):
    at = s.at + delta
    if not 0 <= at < len(s.history):
        return s
    history = list(s.history)
    if delta < 0:
        history[at] = replace(history[at], transition=history[s.at].transition)
    return replace(s, history=tuple(history), at=at, went_back=delta < 0)


def update(s, msg):
    match msg:
        case ("select", i):
            return navigate(s, page_at(s, i))
        case "pick_settings":
            return navigate(s, "Settings")
        case "back":
            return step(s, -1)
        case "forward":
            return step(s, 1)
        case ("mode", i) if 0 <= i < len(MODE_VALUES):
            return replace(s, mode=i)
        case ("expand", i, on) if page_at(s, i) == "Documents":
            return replace(s, docs_expanded=on, docs_loaded=s.docs_loaded or on)
        case ("display", mode):
            return replace(s, display=mode)
        case "pane_event":
            return replace(s, pane_events=s.pane_events + 1)
        case ("option", name, on):
            return replace(s, **{name: on})
    return s


def options(s):
    def box(text, name):
        return xt.checkbox(text, checked=getattr(s, name), on_change=lambda on: ("option", name, on))

    return xt.row(
        xt.combo("Pane display mode", items=MODE_NAMES, sel=s.mode, on_select=lambda i: ("mode", i)),
        xt.button("Forward", enabled=s.at + 1 < len(s.history), on_invoke="forward"),
        box("Hide Settings", "hide_settings"),
        xt.button("Select Settings", on_invoke="pick_settings"),
        box("Hide page header outside Minimal", "hide_header"),
        box("Hide pane toggle", "hide_toggle"),
        box("OpenPaneLength 240", "narrow_pane"),
        box("SelectionFollowsFocus", "follow_focus"),
        gap=12, items="center", wrap="wrap",
    )


def pane_header():
    return xt.navslot(
        xt.row(xt.text("Menu", fontsize=14, textwrap=False), h=48, items="center"),
        key="pane-header", slot="header",
    )


def body(s):
    now = s.history[s.at]
    status = (f"DisplayMode: {DISPLAY_NAMES[s.display]} | Pane events: {s.pane_events} | "
              f"BackStack: {s.at} | ForwardStack: {len(s.history) - s.at - 1}")
    return xt.frame(
        xt.column(
            xt.text(f"Selected: {now.page}", fontsize=14), xt.text(status, fontsize=12),
            key=now.page, gap=6, padding=(16, 12, 16, 12),
        ),
        key="frame", grow=1, page_key=PAGES.index(now.page), transition=now.transition, is_back=s.went_back,
    )


def preview(s):
    mode = MODE_VALUES[s.mode]
    return xt.nav(
        pane_header() if mode == M.TOP else None,
        xt.navslot(xt.text("Pane footer", fontsize=12, margin=(12, 4, 12, 4)), key="pane-footer", slot="footer"),
        xt.navslot(xt.suggest("Find a page", items=SUGGESTIONS, icon="Search"), key="search", slot="search"),
        xt.navslot(xt.text("Page header", fontsize=28, fontweight="semi_bold", margin=(16, 8, 16, 0)), key="page-header", slot="page_header"),
        xt.navslot(xt.text("Navigation preview", fontsize=12, margin=(8, 6, 8, 6)), key="content-overlay", slot="content_overlay"),
        body(s),
        h=440, items=[item for _, item in entries(s)], sel=index_of(s, s.history[s.at].page), display=mode,
        pane_title="Navigation", settings_visible=not s.hide_settings, always_show_header=not s.hide_header,
        showtoggle=not s.hide_toggle, openlen=240 if s.narrow_pane else None, followfocus=s.follow_focus,
        back_enabled=s.at > 0, on_backrequested="back", on_select=lambda i: ("select", i),
        on_expand=lambda i, on: ("expand", i, on), on_displaychanged=lambda m: ("display", m),
        on_opening="pane_event", on_opened="pane_event", on_closing="pane_event", on_closed="pane_event",
    )


def view(s):
    return xt.column(
        common.header("NavigationView", "Try the pane modes, Back, and the built-in Settings item."),
        options(s),
        preview(s),
        gap=16, items="stretch",
    )
