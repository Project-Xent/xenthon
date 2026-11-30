from dataclasses import dataclass

import xenthon as xt

import assets
import common


@dataclass(frozen=True)
class State:
    pass


def update(s, msg):
    return s


def stretch_col(source, fit, label):
    return xt.column(xt.image(w=180, h=110, src=source, fit=fit), xt.text(label, fontsize=12), gap=6)


def labeled(img, label):
    return xt.column(img, xt.text(label, fontsize=12), gap=6)


def view(s):
    source = assets.wallpaper()
    logo = assets.asset("logo.svg")
    spinner = assets.asset("spinner.gif")
    bounce = assets.asset("bounce.png")
    frame = assets.asset("frame.png")
    return xt.column(
        common.header("Image", "WIC-decoded images with the WinUI stretch modes."),
        common.example("The same source under each Stretch mode.", common.card(
            xt.row(
                stretch_col(source, "uniform", "Uniform"),
                stretch_col(source, "fill", "Fill"),
                stretch_col(source, "uniform_to_fill", "UniformToFill"),
                gap=24, wrap="wrap",
            ),
        )),
        common.example("No Width or Height: each image measures to its natural size once its header is decoded off the UI thread.", common.card(
            xt.row(
                labeled(xt.image(src=logo, fit="uniform"), "SVG"),
                labeled(xt.image(src=spinner, fit="uniform"), "Animated GIF"),
                labeled(xt.image(src=bounce, fit="uniform"), "APNG"),
                labeled(xt.image(w=192, h=192, src=logo, fit="uniform"), "SVG at 192 × 192"),
                gap=24, wrap="wrap", items="end",
            ),
        )),
        common.example("NineGrid = 12: corners keep their size, edges and center stretch.", common.card(
            xt.row(
                labeled(xt.image(w=240, h=80, src=frame, fit="fill"), "Fill"),
                labeled(xt.image(w=240, h=80, src=frame, fit="fill", nl=12, nt=12, nr=12, nb=12), "Fill + NineGrid"),
                gap=24, wrap="wrap",
            ),
        )),
        gap=20, items="stretch",
    )
