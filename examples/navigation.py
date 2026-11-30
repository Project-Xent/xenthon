from dataclasses import dataclass, replace

import xenthon as xtk

K = xtk.NavKind
PAGES = [(K.ITEM, "Home", "Home"), (K.ITEM, "List", "Library"), K.SEPARATOR, (K.FOOTER, "Help", "About")]
TITLES = {0: "Home", 1: "Library", 3: "About"}


@dataclass(frozen=True)
class Model:
    page: int = 0
    view: int = 0
    fruit: str = ""
    count: int = 0


def counter(count: int) -> xtk.El:
    return xtk.row(
        xtk.button("−", w=40, on_invoke=-1),
        xtk.text(str(count), w=40),
        xtk.button("+", w=40, style="accent", on_invoke=1),
        gap=8, items="center",
    )


def update(model: Model, msg) -> Model:
    match msg:
        case ("page", i):
            return replace(model, page=i)
        case ("view", i):
            return replace(model, view=i)
        case ("fruit", text):
            return replace(model, fruit=text)
        case ("counter", step):
            return replace(model, count=model.count + step)
    return model


def view(model: Model) -> xtk.El:
    page = xtk.column(
        xtk.text(TITLES.get(model.page, ""), fontsize=28, fontweight="semi_bold"),
        xtk.selector(items=[("List", "List"), ("Edit", "Grid"), (None, "Disabled", True)], sel=model.view,
                     on_select=lambda i: ("view", i)),
        xtk.suggest("Fruit", w=280, text=model.fruit, items=["apple", "banana", "cherry"],
                    on_change=lambda t: ("fruit", t)),
        xtk.map_msg(lambda step: ("counter", step), counter(model.count)),
        xtk.static("footer", lambda: xtk.text("Built with xenthon", fontsize=12)),
        grow=1, gap=16, px=36, py=28,
    )
    return xtk.nav(page, items=PAGES, titlebar=xtk.NavTitleBar.TALL, title="xenthon navigation", sel=model.page, grow=1,
                   on_select=lambda i: ("page", i))


if __name__ == "__main__":
    raise SystemExit(xtk.run(Model(), update, view, title="xenthon navigation"))
