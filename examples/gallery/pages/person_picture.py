from dataclasses import dataclass, replace

import xenthon as xt

import assets
import common


@dataclass(frozen=True)
class State:
    badge: int = 0
    group: bool = False


def update(s, msg):
    match msg:
        case ("badge", delta):
            return replace(s, badge=max(s.badge + delta, 0))
        case ("group", b):
            return replace(s, group=b)
    return s


def labeled(caption, **opts):
    return xt.column(xt.avatar(**opts), xt.text(caption, fontsize=12), gap=8, items="center")


def view(s):
    return xt.column(
        common.header("PersonPicture", "A circular avatar that shows a profile photo, initials derived from a display name, or a placeholder glyph — with an optional badge."),
        common.example("Content modes.", xt.row(
            labeled("Display name", text="John Smith"),
            labeled("Initials", initials="AB"),
            labeled("Placeholder"),
            labeled("Group", group=True),
            gap=24, items="start", wrap="wrap",
        )),
        common.example("Badges.", xt.row(
            labeled("Number", text="Ada Lovelace", badgevalue=4, badgetext="messages"),
            labeled("Overflow", text="Grace Hopper", badgevalue=128),
            labeled("Glyph", text="Alan Turing", badgeglyph="Mail"),
            labeled("Image", text="Katherine Johnson", badgeimage=assets.wallpaper(), badgetext="landscape photo"),
            gap=24, items="start", wrap="wrap",
        )),
        common.example("Live badge + group toggle.", common.card(
            xt.avatar(w=96, h=96, text="Fluxent User", badgevalue=s.badge, group=s.group),
            xt.row(
                xt.button("Badge -", on_invoke=("badge", -1)),
                xt.text(f"Badge: {s.badge}", fontsize=13),
                xt.button("Badge +", on_invoke=("badge", 1)),
                gap=12, items="center", wrap="wrap",
            ),
            xt.checkbox("Group mode", checked=s.group, on_change=lambda b: ("group", b)),
            gap=16, items="center",
        )),
        gap=20, items="stretch",
    )
