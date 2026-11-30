from dataclasses import dataclass, replace

import xenthon as xtk


@dataclass(frozen=True)
class Select:
    index: int


@dataclass(frozen=True)
class Model:
    selected: int = -1


def update(model: Model, msg: Select) -> Model:
    match msg:
        case Select(index):
            return replace(model, selected=index)


def row(i: int) -> xtk.El:
    return xtk.row(
        xtk.text(str(i), w=72, fontsize=12),
        xtk.text(f"Item number {i}", fontsize=14),
        gap=12, items="center",
    )


def view(model: Model) -> xtk.El:
    status = f"Selected row: {model.selected}" if model.selected >= 0 else "Nothing selected yet."
    return xtk.column(
        xtk.text("100,000 rows", fontsize=28, fontweight="semi_bold"),
        xtk.text(status),
        xtk.list(grow=1, itemh=40, mode="single", sel=model.selected, on_select=Select,
                 virtual=xtk.items(100_000, row)),
        grow=1, gap=12, p=32,
    )


if __name__ == "__main__":
    raise SystemExit(xtk.run(Model(), update, view, title="xenthon virtual list"))
