from dataclasses import dataclass, replace
from enum import Enum, auto

import xenthon as xtk


class Msg(Enum):
    INC = auto()
    DEC = auto()
    RESET = auto()


@dataclass(frozen=True)
class Model:
    n: int = 0


def update(model: Model, msg: Msg) -> Model:
    match msg:
        case Msg.INC:
            return replace(model, n=model.n + 1)
        case Msg.DEC:
            return replace(model, n=model.n - 1)
        case Msg.RESET:
            return replace(model, n=0)


def view(model: Model) -> xtk.El:
    return xtk.column(
        xtk.text("Counter", fontsize=28, fontweight="semi_bold"),
        xtk.text(f"Value: {model.n}", fontsize=20),
        xtk.row(
            xtk.button("−", w=48, on_invoke=Msg.DEC),
            xtk.button("+", w=48, style="accent", on_invoke=Msg.INC),
            xtk.button("Reset", style="subtle", on_invoke=Msg.RESET),
            gap=8, items="center",
        ),
        grow=1, gap=16, p=32, items="start",
    )


if __name__ == "__main__":
    raise SystemExit(xtk.run(Model(), update, view, title="xenthon counter"))
