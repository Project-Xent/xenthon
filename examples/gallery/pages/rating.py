from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    value: float = -1.0


def update(s, msg):
    match msg:
        case ("rate", value, _):
            return State(value)
    return s


def view(s):
    out = f"Value: {s.value:.0f}" if s.value >= 0 else "Unset (-1). Click a star to rate."
    return xt.column(
        common.header("RatingControl", "A star strip: hovering previews the prospective rating under the pointer, a click commits, and re-clicking the current rating clears it back to unset (-1)."),
        common.example("An interactive RatingControl with a caption.", common.demo(
            xt.rating(value=s.value, clear=True, text="Your rating", on_rating=lambda v, i: ("rate", v, i)), out,
        )),
        common.example("Read-only, displaying a fractional average as a partial fill.", common.demo(
            xt.rating(value=3.5, readonly=True, text="154 ratings"), "Value: 3.5",
        )),
        gap=20, items="stretch",
    )
