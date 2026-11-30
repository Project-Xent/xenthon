import sys
from dataclasses import dataclass, replace

import xenthon as xt

import common

LINES = ["Last drag was cancelled.", "Last drag was copied.", "Last drag was moved.", "Last drag was linked."]


@dataclass(frozen=True)
class State:
    hover: bool = False
    files: bool = False
    dropped: str = ""
    has_drop: bool = False
    done: int = -1


def update(s, msg):
    match msg:
        case ("hover", v):
            return replace(s, hover=v)
        case ("files", text):
            return replace(s, dropped=text, has_drop=True, files=True)
        case ("text", text):
            return replace(s, dropped=text, has_drop=True, files=False)
        case ("done", d):
            return replace(s, done=d)
    return s


def completed(s):
    if s.done < 0 or s.done > 3:
        return "Drag a card into Explorer, another app, or the target above."
    return LINES[s.done]


def source(label, text, files):
    return xt.column(
        common.card(xt.text(label, fontsize=14)),
        dragtext=text, dragfiles=files, on_dragcompleted=lambda d: ("done", d),
    )


def view(s):
    prompt = "Release to drop." if s.hover else "Drag files from Explorer or text from another app onto this card."
    result = s.dropped if s.has_drop else "Nothing dropped yet."
    target = xt.column(
        common.card(
            xt.text(prompt, fontsize=14, fontweight="semi_bold"),
            xt.text("Files:" if s.files else "Text:", fontsize=12),
            xt.text(result, fontsize=14),
            gap=12, items="stretch",
        ),
        drop="copy", on_draghover=lambda v: ("hover", v),
        on_dropfiles=lambda t: ("files", t), on_droptext=lambda t: ("text", t),
    )
    return xt.column(
        common.header("Drag and drop", "OLE drag and drop: drop targets, drag sources, and the system drag image."),
        common.example("A drop target that copies files or text.", target),
        common.example("Drag sources. The file card offers this gallery's executable.", xt.column(
            xt.row(
                source("Drag this text", "Hello from Xent", ""),
                source("Drag this program file", "", sys.executable),
                gap=12,
            ),
            xt.text(completed(s), fontsize=14),
            gap=12, items="start",
        )),
        gap=20, items="stretch",
    )
