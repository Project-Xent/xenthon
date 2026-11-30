from dataclasses import dataclass

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    solid: int = 0x0078D4FF
    alpha: int = 0xE81123C0


def update(s, msg):
    match msg:
        case ("solid", v):
            return State(v & 0xFFFFFFFF, s.alpha)
        case ("alpha", v):
            return State(s.solid, v & 0xFFFFFFFF)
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
        gap=20, items="stretch",
    )
