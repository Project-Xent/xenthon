from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    value: float = -1.0
    glyph: float = -1.0


def update(s, msg):
    match msg:
        case ("rate", value, _):
            return replace(s, value=value)
        case ("glyph", value, _):
            return replace(s, glyph=value)
    return s


def rated(value):
    return f"Value: {value:.0f}" if value >= 0 else "Unset (-1). Click a star to rate."


def view(s):
    return xt.column(
        common.header("RatingControl", "A star strip: hovering previews the prospective rating under the pointer, a click commits, and re-clicking the current rating clears it back to unset (-1)."),
        common.example("An interactive RatingControl with a caption.", common.demo(
            xt.rating(value=s.value, clear=True, text="Your rating", on_rating=lambda v, i: ("rate", v, i)), rated(s.value),
        )),
        common.example("Read-only, displaying a fractional average as a partial fill.", common.demo(
            xt.rating(value=3.5, readonly=True, text="154 ratings"), "Value: 3.5",
        )),
        common.example("Custom ItemInfo glyphs.", common.demo(
            xt.rating(value=s.glyph, clear=True, glyph="\uEB52", unsetglyph="\uEB51", on_rating=lambda v, i: ("glyph", v, i)),
            rated(s.glyph),
        )),
        gap=20, items="stretch",
    )
