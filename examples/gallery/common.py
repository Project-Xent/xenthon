import re

import xenthon as xt

from gallery_pages import ALIASES, ENTRIES, Page

SEARCH_LIMIT = 8

NAV_ITEMS = [(e.kind, e.icon, e.label) for e in ENTRIES]


def label(page):
    return ENTRIES[page].label or ""


def blurb(page):
    return ENTRIES[page].blurb


def is_category(page):
    return page.name.startswith("cat_")


def header(title, text):
    return xt.column(
        xt.text(title, fontsize=28, fontweight="semi_bold"),
        xt.text(text, fontsize=13),
        gap=8,
    )


def example(caption, content):
    return xt.column(xt.text(caption, fontsize=14), content, gap=8, items="stretch")


def output(value):
    return xt.column(
        xt.text("Output:", fontsize=12, fontweight="semi_bold"),
        xt.text(value, fontsize=14),
        gap=4, w=260,
    )


def demo(controls, out=None):
    controls = controls if isinstance(controls, (list, tuple)) else [controls]
    items = xt.row(*controls, gap=16, items="center", wrap="wrap")
    return xt.card(
        xt.row(items, output(out) if out is not None else None,
               gap=16, items="center", justify="space_between", fill=True, wrap="wrap"),
        items="stretch", fill=True,
    )


def card(*children, **kw):
    return xt.card(*children, **kw)


def category(page):
    return xt.column(
        header(label(page), blurb(page)),
        xt.text("Expand this group in the navigation pane to pick a control.", fontsize=13),
        gap=20, items="stretch",
    )


def _key(text):
    return re.sub(r"[^0-9a-z]", "", text.lower())


def _match(query, text):
    k = _key(text)
    at = k.find(query)
    if at < 0:
        return 0
    if at:
        return 1
    return 3 if k == query else 2


def _rank(query, page):
    best = _match(query, label(page))
    for alias_page, alias in ALIASES:
        if alias_page == page:
            best = max(best, _match(query, alias))
    return best


def search(query):
    k = _key(query)
    if not k:
        return []
    out = []
    for want in (3, 2, 1):
        for entry in ENTRIES:
            if len(out) == SEARCH_LIMIT:
                return out
            if entry.label and _rank(k, entry.page) == want:
                out.append(entry.label)
    return out


def find(query):
    k = _key(query)
    if not k:
        return None
    found = None
    ambiguous = False
    for entry in ENTRIES:
        if not entry.label:
            continue
        rank = _rank(k, entry.page)
        if rank == 3:
            return entry.page
        if rank:
            ambiguous = ambiguous or found is not None
            found = entry.page
    return None if ambiguous else found
