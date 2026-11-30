from dataclasses import dataclass, replace

import xenthon as xt

import common


@dataclass(frozen=True)
class State:
    name: str = ""
    password: str = ""


def update(s, msg):
    match msg:
        case ("name", t):
            return replace(s, name=t)
        case ("password", t):
            return replace(s, password=t)
    return s


def view(s):
    chars = len(s.password)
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
        gap=20, items="stretch",
    )
