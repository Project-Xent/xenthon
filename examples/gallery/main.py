import importlib
from dataclasses import dataclass, field, replace

import xenthon as xt

import backdrop
import common
from gallery_pages import Page
from pages import home, settings

CONTENT_PAGES = {p.name for p in Page if not common.is_category(p) and p.name not in ("home", "sep", "settings")}
_modules = {}


def page_module(name):
    if name not in _modules:
        _modules[name] = importlib.import_module(f"pages.{name}")
    return _modules[name]


@dataclass(frozen=True)
class Gallery:
    page: Page = Page.home
    prev: Page = Page.home
    query: str = ""
    rtl: bool = False
    top_nav: bool = False
    states: dict = field(default_factory=dict)


def go(model, page):
    if page == model.page:
        return model
    states = model.states
    if model.page == Page.textbox and "textbox" in states:
        states = {**states, "textbox": page_module("textbox").leave(states["textbox"])}
    return replace(model, prev=model.page, page=page, states=states)


def update(model, msg):
    match msg:
        case ("nav", i):
            return go(model, Page(i))
        case ("search_text", text):
            return replace(model, query=text)
        case ("search_query", text):
            page = common.find(text)
            return replace(go(model, page), query="") if page is not None else model
        case ("rtl", value):
            return replace(model, rtl=value)
        case ("top_nav", value):
            return replace(model, top_nav=value)
        case ("page", name, inner):
            mod = page_module(name)
            current = model.states.get(name) or mod.State()
            return replace(model, states={**model.states, name: mod.update(current, inner)})
    return model


def page_view(model):
    page = model.page
    if common.is_category(page):
        return common.category(page)
    if page == Page.settings:
        return settings.view(model.rtl, model.top_nav)
    if page.name in CONTENT_PAGES:
        mod = page_module(page.name)
        state = model.states.get(page.name) or mod.State()
        return xt.map_msg(lambda m, n=page.name: ("page", n, m), mod.view(state))
    return home.view()


def search_slot(model):
    return xt.navslot(
        xt.suggest("Search controls", text=model.query, items=common.search(model.query), icon="Search",
                   on_change=lambda t: ("search_text", t), on_query=lambda t, i: ("search_query", t)),
        key="control-search", slot="search",
    )


def view(model):
    mode = xt.NavPaneMode.TOP if model.top_nav else xt.NavPaneMode.AUTO
    transition = xt.nav_transition(model.prev, model.page, mode)
    body = xt.frame(
        xt.scroll(
            xt.column(page_view(model), px=36, py=28, items="stretch", fill=True),
            key=int(model.page), grow=1, fill=True, items="stretch",
        ),
        key="page-frame", grow=1, transition=transition, page_key=int(model.page) + 1,
    )
    shell = xt.nav(
        search_slot(model), body,
        items=common.NAV_ITEMS, sel=int(model.page), display=mode,
        titlebar=xt.NavTitleBar.TALL, back_button="collapsed", title="FluXent Gallery",
        settings_visible=False, grow=1, on_select=lambda i: ("nav", i),
    )
    return xt.column(shell, grow=1, items="stretch", flow="rtl" if model.rtl else "ltr")


if __name__ == "__main__":
    saved = backdrop.load()
    states = {"materials": page_module("materials").State(saved)}
    raise SystemExit(xt.run(
        Gallery(states=states), update, view,
        title="FluXent Gallery (Python)", width=1100, height=760, backdrop=xt.Backdrop(saved),
    ))
