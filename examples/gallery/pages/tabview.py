from dataclasses import dataclass

import xenthon as xt

import common

MAX_TABS = 8


@dataclass(frozen=True)
class State:
    ids: tuple = (1, 2, 3)
    next: int = 4
    sel: int = 0


def selection_after_close(s, index):
    count = len(s.ids)
    if count == 1:
        return -1
    sel = max(s.sel, 0)
    if sel > index:
        return s.sel - 1
    if sel != index:
        return s.sel
    return index if index < count - 1 else count - 2


def close_tab(s, index):
    if index >= len(s.ids):
        return s
    return State(s.ids[:index] + s.ids[index + 1:], s.next, selection_after_close(s, index))


def selection_after_move(sel, source, target):
    if sel == source:
        return target
    if source < sel <= target:
        return sel - 1
    if target <= sel < source:
        return sel + 1
    return sel


def move_tab(s, source, target):
    count = len(s.ids)
    if source >= count or target >= count:
        return s
    ids = list(s.ids)
    ids.insert(target, ids.pop(source))
    return State(tuple(ids), s.next, selection_after_move(s.sel, source, target))


def add_tab(s):
    if len(s.ids) >= MAX_TABS:
        return s
    return State(s.ids + (s.next,), s.next + 1, len(s.ids))


def update(s, msg):
    match msg:
        case ("select", i):
            return State(s.ids, s.next, i)
        case ("close", i):
            return close_tab(s, i)
        case ("move", source, target):
            return move_tab(s, source, target)
        case "add":
            return add_tab(s)
    return s


def view(s):
    tabs = [("OpenFile", f"Document {i}") for i in s.ids]
    sel = s.sel if 0 <= s.sel < len(s.ids) else 0
    content = None
    if s.ids:
        content = xt.column(
            xt.text(f"Document {s.ids[sel]}", fontsize=20, fontweight="semi_bold"),
            xt.text("This page is a function of the model's selection — the same view subtree follows it.", fontsize=13),
            gap=8, p=16,
        )
    return xt.column(
        common.header("TabView", "Tabs live in the model: selection, close, and add update the retained control."),
        common.example("A TabView with closable tabs and an add button.", xt.tabs(
            content, h=280, items=tabs, sel=sel, addvisible=True,
            on_select=lambda i: ("select", i), on_close=lambda i: ("close", i),
            on_move=lambda a, b: ("move", a, b), on_invoke="add",
        )),
        common.example("Compact width mode, OnHover close buttons, non-closable first tab, reorder disabled.", xt.tabs(
            xt.column(xt.text("Compact + OnHover close + Pinned tab"), p=12),
            h=160, sel=0, widthmode="compact", closeoverlay="on_hover", reorder=False,
            items=[xt.Tab("Pin", "Pinned", False), xt.Tab("Document", "Alpha"), xt.Tab("Document", "Beta")],
        )),
        gap=20, items="stretch",
    )
