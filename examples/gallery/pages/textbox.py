from dataclasses import dataclass, replace

import xenthon as xt

import common

READONLY_LOG = (
    "Build log (read-only scrollable)\n"
    "[1/4] Configure llvm-mingw C23 target\n"
    "[2/4] Compile xent-core DirectWrite backend\n"
    "[3/4] Verify WinUI TextBox top alignment\n"
    "[4/4] Package 60fps composition assets\n"
    "Done: 0 warnings, 0 errors."
)


@dataclass(frozen=True)
class State:
    name: str = ""
    password: str = ""
    notes: str = ""
    sel_text: str = "Hello Xent TextBox"
    sel_start: int = 0
    sel_length: int = 0
    pastes: int = 0
    sel_push: int = 0


def update(s, msg):
    match msg:
        case ("name", t):
            return replace(s, name=t)
        case ("password", t):
            return replace(s, password=t)
        case ("notes", t):
            return replace(s, notes=t)
        case ("sel_text", t):
            return replace(s, sel_text=t)
        case ("sel", start, length):
            return replace(s, sel_start=int(start), sel_length=int(length))
        case "sel_five":
            return replace(s, sel_start=0, sel_length=5, sel_push=s.sel_push + 1)
        case "paste":
            return replace(s, pastes=s.pastes + 1)
    return s


def leave(s):
    return replace(s, sel_push=0)


def view(s):
    chars = len(s.password)
    note_chars = len(s.notes)
    note_lines = 0 if not s.notes else 1 + s.notes.count("\n")
    return xt.column(
        common.header("TextBox", "A TextBox posts its content on every edit; the model decides what to keep."),
        common.example("A simple TextBox.", common.demo(
            xt.textbox("Enter your name", w=300, text=s.name, on_change=lambda t: ("name", t)),
            f"Hello, {s.name}!" if s.name else "Waiting for input…",
        )),
        common.example("A PasswordBox hides what you type.", common.demo(
            xt.password("Enter a password", w=300, text=s.password, on_change=lambda t: ("password", t)),
            f"{chars} character{'' if chars == 1 else 's'}",
        )),
        common.example("A multiline TextBox.", common.demo(
            xt.textbox(
                "Enter notes (Enter inserts a newline)",
                w=380,
                h=120,
                text=s.notes,
                multiline=True,
                on_change=lambda t: ("notes", t),
            ),
            f"{note_chars} character{'' if note_chars == 1 else 's'}, {note_lines} line{'' if note_lines == 1 else 's'}",
        )),
        common.example("A read-only multiline TextBox.", common.demo(
            xt.textbox("", w=380, h=96, text=READONLY_LOG, multiline=True, readonly=True),
            "Scrollable read-only log",
        )),
        common.example("Controlled selection and paste notification.", common.demo(
            xt.column(
                xt.textbox(
                    "Select or paste here", w=340, text=s.sel_text, focus=s.sel_push or None,
                    selstart=s.sel_start, sellength=s.sel_length, on_change=lambda t: ("sel_text", t),
                    on_selection=lambda start, length: ("sel", start, length), on_paste=lambda _: "paste",
                ),
                xt.button("Select first 5", on_invoke="sel_five"),
                gap=8, items="start",
            ), f"Selection: {s.sel_start}, {s.sel_length} | Pastes: {s.pastes}",
        )),
        gap=20, items="stretch",
    )
