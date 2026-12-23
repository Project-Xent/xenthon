from dataclasses import dataclass, replace

import xenthon as xt

import common

DOCS_CHILDREN = (xt.TreeNode("Proposal.docx"), xt.TreeNode("Budget.xlsx"))
PICTURES_CHILDREN = (xt.TreeNode("Vacation"), xt.TreeNode("Screenshots"))


@dataclass(frozen=True)
class State:
    sel: int = 0
    invoke: int = -1
    docs_expanded: bool = True
    pictures_expanded: bool = False
    lazy_loaded: bool = False
    lazy_expanded: bool = False


def update(s, msg):
    match msg:
        case ("select", index, _):
            return replace(s, sel=max(index, 0))
        case ("invoke", index):
            return replace(s, invoke=index)
        case ("expand", 0, expanded):
            return replace(s, docs_expanded=expanded)
        case ("expand", index, expanded):
            pictures = 3 if s.docs_expanded else 1
            return replace(s, pictures_expanded=expanded) if index == pictures else s
        case ("lazy_expand", 0, expanded):
            return replace(s, lazy_loaded=s.lazy_loaded or expanded, lazy_expanded=expanded)
    return s


def lazy_folder(s):
    if s.lazy_loaded:
        return xt.TreeNode("Lazy Folder (Loaded)", "Folder", s.lazy_expanded,
                           children=(xt.TreeNode("Loaded A"), xt.TreeNode("Loaded B")))
    return xt.TreeNode("Lazy Folder (Click chevron)", "Folder", s.lazy_expanded, unrealized=True)


def view(s):
    sel = f"Selected flat row: {s.sel - 1}" if s.sel > 0 else "Nothing selected."
    inv = f"Last invoked: {s.invoke}" if s.invoke >= 0 else "Double-click a row to invoke."
    roots = [
        xt.TreeNode("Documents", "Folder", s.docs_expanded, children=DOCS_CHILDREN),
        xt.TreeNode("Pictures", "Pictures", s.pictures_expanded, children=PICTURES_CHILDREN),
        xt.TreeNode("Music", "MusicNote"),
    ]
    return xt.column(
        common.header("TreeView", "Hierarchical data flattened into a virtualized list. Chevron toggles expand; row selects and invokes."),
        common.example("Sample folder tree.", xt.column(
            xt.tree(h=280, items=roots, sel=s.sel,
                    on_select=lambda i, on: ("select", i, on),
                    on_invoke=lambda i: ("invoke", i),
                    on_expand=lambda i, on: ("expand", i, on)),
            xt.text(sel, fontsize=13),
            xt.text(inv, fontsize=13),
            gap=12, items="stretch",
        )),
        common.example("Custom glyphs (+/-) and HasUnrealizedChildren lazy loading on expand.", xt.tree(
            h=140, items=[lazy_folder(s)], expandedglyph="-", collapsedglyph="+",
            on_expand=lambda i, on: ("lazy_expand", i, on),
        )),
        gap=20, items="stretch",
    )
