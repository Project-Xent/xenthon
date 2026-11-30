from dataclasses import dataclass

import xenthon as xt

import backdrop
import common

NAMES = ["None", "Mica", "Mica Alt", "Acrylic"]
DWM = ["DWMSBT_NONE", "DWMSBT_MAINWINDOW", "DWMSBT_TABBEDWINDOW", "DWMSBT_TRANSIENTWINDOW"]
WHAT = [
    "No material: the window paints solid_background and is fully opaque.",
    "Mica: the desktop wallpaper is blurred behind the window.",
    "Mica Alt (Tabbed): Mica with a stronger tint, for tabbed shells.",
    "Acrylic: a live blur of whatever sits behind the window.",
]


@dataclass(frozen=True)
class State:
    current: int = backdrop.DEFAULT


def update(s, msg):
    match msg:
        case ("pick", i) if 0 <= i < len(NAMES):
            backdrop.apply(i)
            return State(i)
    return s


def choice(s, i):
    return xt.button(NAMES[i], style="accent" if s.current == i else "standard", on_invoke=("pick", i))


def patch(card, caption, note):
    body = (
        xt.text(caption, fontsize=14, fontweight="semi_bold"),
        xt.text(note, fontsize=12),
    )
    make = xt.card if card else xt.column
    return make(*body, grow=1, gap=6, padding=(16, 14, 16, 14))


def view(s):
    cur = min(max(s.current, 0), 3)
    return xt.column(
        common.header("Materials", "System backdrops (Mica, Mica Alt, Acrylic) applied to the real window. These are DWM materials: Fluxent asks for one, then keeps the client area transparent wherever nothing is painted."),
        common.example("Backdrop", xt.row(*[choice(s, i) for i in range(4)], gap=8, items="center", wrap="wrap")),
        xt.column(
            xt.text(f"Active: {NAMES[cur]}  ({DWM[cur]})", fontsize=13, fontweight="semi_bold"),
            xt.text(WHAT[cur], fontsize=12),
            gap=4,
        ),
        common.example("See-through vs painted", xt.row(
            patch(False, "Bare page", "Nothing paints here - the backdrop is the background."),
            patch(True, "Card", "Cards paint card_bg_default, which hides the material."),
            gap=12, items="stretch", fill=True,
        )),
        xt.text("The backdrop belongs to the window, not to elements inside it: anything that paints an opaque background covers it. Requires Windows 11 22H2 (build 22621) or newer; below that Fluxent clamps the backdrop to None. Your choice is written to fluxent-gallery.ini under LOCALAPPDATA and restored on the next run.", fontsize=12),
        gap=20, items="stretch",
    )
