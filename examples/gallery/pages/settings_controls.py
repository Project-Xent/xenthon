from dataclasses import dataclass, replace

import xenthon as xt

import common

THEMES = ["Light", "Dark", "Use system setting"]
NARROW = [560, 420, 260]


@dataclass(frozen=True)
class State:
    on: tuple = (True, True, True, True, True)
    theme: int = 2
    clicks: tuple = (0, 0, 0, 0)
    expanded: bool = True
    checked: bool = False


def with_at(items, index, value):
    return tuple(value if i == index else v for i, v in enumerate(items))


def update(s, msg):
    match msg:
        case ("switch", slot, on):
            return replace(s, on=with_at(s.on, slot, on))
        case ("theme", i):
            return replace(s, theme=i)
        case ("click", slot):
            return replace(s, clicks=with_at(s.clicks, slot, s.clicks[slot] + 1))
        case ("expand", v):
            return replace(s, expanded=v)
        case ("check", v):
            return replace(s, checked=v)
        case "reset":
            return replace(s, clicks=(s.clicks[0], s.clicks[1], 0, 0), checked=False)
    return s


def section(title):
    return xt.text(title, fontsize=14, fontweight="semi_bold", ml=1, mt=30, mb=6)


def toggle(s, slot):
    return xt.toggleswitch(checked=s.on[slot], on_change=lambda on: ("switch", slot, on))


def clicked(s, slot):
    return f"Clicked {s.clicks[slot]} times."


def expander(s):
    return xt.settingsexpander(
        "SettingsExpander",
        xt.navslot(xt.button("Reset", style="accent", on_invoke="reset"), key="content", settingsslot="header_content"),
        xt.settingscard("A basic SettingsCard within a SettingsExpander", xt.button("Button", on_invoke=("click", 2)),
                        description=clicked(s, 2)),
        xt.settingscard("Item can be clicked too", description=f"The whole row is one button. {clicked(s, 3)}",
                        clickable=True, on_invoke=("click", 3)),
        xt.settingscard(xt.checkbox("Left-aligned content", checked=s.checked, on_change=lambda v: ("check", v)),
                        align="left"),
        icon="\ue91b", description="The header keeps its own control; the items are revealed below it.",
        expanded=s.expanded, on_toggle=lambda v: ("expand", v),
    )


def narrow(s, i):
    return xt.settingscard(f"{NARROW[i]} px wide", toggle(s, 2 + i), icon="\ue701", w=NARROW[i],
                           description="Below 476 the content wraps; below 286 the icon hides.")


def view(s):
    return xt.column(
        common.header("SettingsCard & SettingsExpander", "Rows for a settings page, with a header and a control."),
        section("Cards"),
        xt.settingscard("Toggle card", toggle(s, 0), icon="\ue716", description="A card that hosts a ToggleSwitch."),
        xt.settingscard("App theme", xt.combo(items=THEMES, sel=s.theme, on_select=lambda i: ("theme", i)),
                        icon="\ue799", description="A card that hosts a ComboBox."),
        xt.settingscard("Clickable card", icon="\ue768", description=clicked(s, 0), clickable=True, on_invoke=("click", 0)),
        xt.settingscard("Clickable card without the action icon", icon="\ue72e", description=clicked(s, 1),
                        clickable=True, actionvisible=False, on_invoke=("click", 1)),
        xt.settingscard("Disabled card", toggle(s, 1), icon="\ue701", description="Its content is disabled with it.",
                        enabled=False),
        section("Expander"),
        expander(s),
        section("Narrow widths"),
        *[narrow(s, i) for i in range(len(NARROW))],
        gap=4, items="stretch",
    )
