from dataclasses import dataclass, replace

import xenthon as xt

import common

STRETCH_NAMES = ("None", "Fill", "Uniform", "UniformToFill")
STRETCH_MODES = ("none", "fill", "uniform", "uniform_to_fill")


@dataclass(frozen=True)
class State:
    stretch: int = 2


def update(s, msg):
    match msg:
        case ("stretch", i):
            return replace(s, stretch=i)
    return s


def tile(label, shape):
    return xt.column(
        common.card(shape),
        xt.text(label, fontsize=12),
        gap=6,
        items="center",
    )


def canvas_bytes():
    dl = xt.Dl()
    bg = xt.LinearGrad(12.0, 12.0, 348.0, 148.0, 0x0F172AFF, 0x1E3A8AFF)
    wave = xt.LinearGrad(28.0, 32.0, 326.0, 120.0, 0x38BDF8FF, 0xA855F7FF)
    dl.fill_rrect(0.0, 0.0, 360.0, 160.0, 12.0, 12.0, 0x0F172AFF)
    dl.fill_rect_grad(12.0, 12.0, 336.0, 136.0, bg)
    p = dl.path_begin()
    dl.path_move(28.0, 120.0)
    dl.path_cubic(76.0, 22.0, 136.0, 22.0, 184.0, 92.0)
    dl.path_arc(48.0, 48.0, 0.0, False, True, 284.0, 92.0)
    dl.path_line(326.0, 44.0)
    dl.stroke_path_grad(p, wave, width=3.5, start_cap=xt.LineCap.ROUND, end_cap=xt.LineCap.ROUND)
    q = dl.path_begin()
    dl.path_move(220.0, 126.0)
    dl.path_quad(276.0, 102.0, 332.0, 126.0)
    dl.stroke_path(q, 0xFBBF24FF, width=2.0, dash_cap=xt.LineCap.ROUND, dashes=(8.0, 5.0))
    dl.fill_ellipse(22.0, 114.0, 12.0, 12.0, 0x38BDF8FF)
    dl.fill_ellipse(320.0, 38.0, 12.0, 12.0, 0xA855F7FF)
    return dl.finish()


CANVAS_BYTES = canvas_bytes()


def view(s):
    st = STRETCH_MODES[s.stretch]
    fill_grad = xt.LinearGrad(0.0, 0.0, 120.0, 84.0, 0x0EA5E9FF, 0x6366F1FF)
    stroke_grad = xt.LinearGrad(0.0, 0.0, 120.0, 84.0, 0xF97316FF, 0xEC4899FF)
    wave = ((8.0, 60.0), (32.0, 16.0), (60.0, 62.0), (88.0, 18.0), (112.0, 48.0))
    star = ((50.0, 4.0), (80.0, 82.0), (6.0, 32.0), (94.0, 32.0), (20.0, 82.0))
    btns = [
        xt.button(label, style="accent" if i == s.stretch else "standard", on_invoke=lambda i=i: ("stretch", i))
        for i, label in enumerate(STRETCH_NAMES)
    ]
    return xt.column(
        common.header(
            "Shapes & Canvas",
            "WinUI vector shapes (Rectangle, Ellipse, Line, Polyline, Polygon, Path) sharing XentDl geometry & gradients, plus an open Canvas recording surface.",
        ),
        common.example(
            "Standard vector shapes with shared Stretch mode.",
            xt.column(
                xt.row(*btns, gap=8, wrap="wrap"),
                xt.row(
                    tile("Rectangle", xt.rectangle(w=120.0, h=84.0, rx=14.0, ry=14.0, fillgrad=fill_grad, stroke=0xFFFFFFFF, strokewidth=2.0)),
                    tile("Ellipse", xt.ellipse(w=120.0, h=84.0, fill=0x10B981CC, strokegrad=stroke_grad, strokewidth=3.0, stretch=st)),
                    tile(
                        "Line (dashed)",
                        xt.line(
                            w=120.0, h=84.0,
                            x1=8.0, y1=64.0, x2=110.0, y2=16.0,
                            stroke=0xF59E0BFF, strokewidth=3.5,
                            startcap="round", endcap="round", dashcap="round",
                            dasharray=(6.0, 4.0), stretch=st,
                        ),
                    ),
                    tile("Polyline", xt.polyline(w=120.0, h=84.0, points=wave, stroke=0x38BDF8FF, strokewidth=3.0, linejoin="round", stretch=st)),
                    tile(
                        "Polygon (EvenOdd)",
                        xt.polygon(w=120.0, h=84.0, points=star, fill=0xA855F7B0, stroke=0xE879F9FF, strokewidth=2.0, fillrule="evenodd", stretch=st),
                    ),
                    tile(
                        "Path (SVG)",
                        xt.path(
                            "F1 M 12 48 C 28 8, 60 8, 60 40 C 60 72, 92 72, 108 32",
                            w=120.0, h=84.0, fillgrad=fill_grad, stroke=0xF43F5EFF, strokewidth=2.5, stretch=st,
                        ),
                    ),
                    gap=16,
                    wrap="wrap",
                ),
                xt.text(f"Active Stretch: {STRETCH_NAMES[s.stretch]}", fontsize=13),
                gap=12,
                items="stretch",
            ),
        ),
        common.example(
            "Canvas surface recording custom XentDl commands.",
            xt.canvas(w=360.0, h=160.0, dl=CANVAS_BYTES),
        ),
        gap=20,
        items="stretch",
    )
