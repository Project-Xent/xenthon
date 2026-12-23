from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    back: int = 0
    pane: int = 0
    slots: bool = False


def update(s, msg):
    match msg:
        case "back":
            return replace(s, back=s.back + 1)
        case "pane":
            return replace(s, pane=s.pane + 1)
        case "slots":
            return replace(s, slots=not s.slots)
    return s


def slots_demo(visible):
    if not visible:
        return xt.titlebar("FluXent Gallery", subtitle="Preview")
    return xt.titlebar(
        "FluXent Gallery",
        xt.navslot(xt.text("Left header", fontsize=12), key="left-header", titleslot="left_header"),
        xt.navslot(xt.button("Remove slots", on_invoke="slots"), key="content", titleslot="content"),
        xt.navslot(xt.text("Right header", fontsize=12), key="right-header", titleslot="right_header"),
        subtitle="Preview",
    )


def view(s):
    return xt.column(
        common.header("TitleBar", "A window title-bar band: an app icon, title and subtitle, plus optional back and pane-toggle buttons. Opt into window integration to make the band drag the window."),
        common.example("Icon, title, subtitle, back and pane-toggle buttons.", xt.card(
            xt.titlebar("FluXent Gallery", subtitle="Preview", icon="Home", showback=True, showtoggle=True,
                        on_invoke="back", on_toggle="pane"),
            gap=0, items="stretch", padding=(0, 0, 0, 0),
        )),
        common.example("Content, left header, and right header", xt.column(
            xt.button("Toggle title bar slots", on_invoke="slots"),
            slots_demo(s.slots),
            gap=8, items="stretch",
        )),
        common.example("Button events.", common.card(
            xt.text(f"Back clicks: {s.back}.  Pane-toggle clicks: {s.pane}.", fontsize=13),
        )),
        gap=20, items="stretch",
    )
