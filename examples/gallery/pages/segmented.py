from dataclasses import dataclass, replace

import xenthon as xt

import common

LABELED = [xt.Segment("All", "List"), xt.Segment("Music", "MusicNote"), xt.Segment("Video", "Video"), xt.Segment("Photos", "Pictures")]
ICONS = [xt.Segment(icon=item.icon, tip=item.text) for item in LABELED]
PLAIN = [xt.Segment("Day"), xt.Segment("Week"), xt.Segment("Month"), xt.Segment("Year", disabled=True)]

DEMOS = [
    ("Icon and text items; nothing is selected until you pick one.", LABELED, {}),
    ("Icon-only items with tooltips.", ICONS, {}),
    ("Text-only items; the last one is disabled.", PLAIN, {}),
    ("A vertical strip stacks the icon above the text.", LABELED, {"dir": "column"}),
    ("The Pivot style.", PLAIN, {"style": "pivot"}),
    ("The Button style.", LABELED, {"style": "button"}),
]


@dataclass(frozen=True)
class State:
    selected: tuple = (-1, 0, 0, 0, 0, 0)
    ranges: tuple = ()


def update(s, msg):
    match msg:
        case ("select", strip, index):
            return replace(s, selected=tuple(index if i == strip else v for i, v in enumerate(s.selected)))
        case ("ranges", ranges):
            return replace(s, ranges=tuple(ranges))
    return s


def status(items, sel):
    if not 0 <= sel < len(items):
        return "Nothing selected yet"
    return f"Selected: {items[sel].text or items[sel].tip}"


def strip(s, i):
    caption, items, look = DEMOS[i]
    return common.example(caption, common.demo(
        xt.segmented(items=items, sel=s.selected[i], on_select=lambda index: ("select", i, index), **look),
        status(items, s.selected[i]),
    ))


def view(s):
    count = sum(r.last - r.first + 1 for r in s.ranges)
    return xt.column(
        common.header("Segmented", "A compact set of mutually exclusive or combinable options in one strip."),
        *[strip(s, i) for i in range(len(DEMOS))],
        common.example("Multiple selection.", common.demo(
            xt.segmented(items=LABELED, sel=-1, mode="multiple", selranges=s.ranges,
                         on_selectranges=lambda ranges, _: ("ranges", ranges)),
            f"Selected: {count}",
        )),
        gap=20, items="stretch",
    )
