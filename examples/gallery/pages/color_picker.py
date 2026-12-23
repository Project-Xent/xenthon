from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    solid: int = 0x0078D4FF
    alpha: int = 0xE81123C0
    ring: int = 0x3B82F6FF
    box_shape: bool = False
    hide_spectrum: bool = False


def update(s, msg):
    match msg:
        case ("solid", v):
            return replace(s, solid=v & 0xFFFFFFFF)
        case ("alpha", v):
            return replace(s, alpha=v & 0xFFFFFFFF)
        case ("ring", v):
            return replace(s, ring=v & 0xFFFFFFFF)
        case ("box_shape", v):
            return replace(s, box_shape=v)
        case ("hide_spectrum", v):
            return replace(s, hide_spectrum=v)
    return s


def hex_text(rgba):
    return f"#{rgba:08X}"


def view(s):
    return xt.column(
        common.header("ColorPicker", "A spectrum, a hue slider and channel inputs. Drag in the spectrum or type a value; the color updates live."),
        common.example("A ColorPicker without alpha.", common.demo(
            xt.colorpicker(color=s.solid, on_value=lambda v: ("solid", v)), hex_text(s.solid),
        )),
        common.example("With the alpha channel enabled.", common.demo(
            xt.colorpicker(color=s.alpha, alpha=True, on_value=lambda v: ("alpha", v)), hex_text(s.alpha),
        )),
        common.example("Ring spectrum, PreviousColor, Hue range (180..300), More button, and section visibility.", common.demo(
            xt.column(
                xt.row(
                    xt.checkbox("Box shape", checked=s.box_shape, on_change=lambda v: ("box_shape", v)),
                    xt.checkbox("Hide spectrum", checked=s.hide_spectrum, on_change=lambda v: ("hide_spectrum", v)),
                    gap=16, wrap="wrap",
                ),
                xt.colorpicker(
                    color=s.ring, prevcolor=0x10B981FF, hasprevcolor=True, morebutton=True,
                    spectrumvis=not s.hide_spectrum, channelinputvis=False,
                    spectrumshape="box" if s.box_shape else "ring", spectrum="hue_value", minhue=180, maxhue=300,
                    on_value=lambda v: ("ring", v),
                ),
                gap=12,
            ), hex_text(s.ring),
        )),
        gap=20, items="stretch",
    )
