from typing import NamedTuple

from ._reconcile import El as _El, el as _el
from ._reconcile import SPEC_CONTAINER, SPEC_TEXT, SPEC_BUTTON, SPEC_TOGGLE, SPEC_CHECKBOX, SPEC_RADIO, SPEC_TOGGLESWITCH, SPEC_SLIDER, SPEC_TEXTBOX, SPEC_SCROLL, SPEC_IMAGE, SPEC_PROGRESS, SPEC_LIST, SPEC_TAB, SPEC_CARD, SPEC_DIVIDER, SPEC_CANVAS, SPEC_PASSWORD, SPEC_NUMBER, SPEC_LINK, SPEC_REPEAT, SPEC_PROGRESSRING, SPEC_BADGE, SPEC_TOOLTIP, SPEC_FLYOUT, SPEC_MENUFLY, SPEC_DROPDOWN, SPEC_SPLIT, SPEC_COMBO, SPEC_EXPANDER, SPEC_EXPHEAD, SPEC_EXPBODY, SPEC_INFOBAR, SPEC_DIALOG, SPEC_DIALOGBODY, SPEC_MENUBAR, SPEC_MENUITEM, SPEC_NAV, SPEC_NAVITEM, SPEC_TABS, SPEC_TABITEM, SPEC_LISTITEM, SPEC_LISTBOX, SPEC_GRIDVIEW, SPEC_REPEATER, SPEC_ITEMSVIEW, SPEC_FLIP, SPEC_PIPS, SPEC_SUGGEST, SPEC_TOGGLESPLIT, SPEC_RADIOGROUP, SPEC_RATING, SPEC_SELECTOR, SPEC_SELECTORITEM, SPEC_BREADCRUMB, SPEC_CRUMB, SPEC_TEACHTIP, SPEC_TREE, SPEC_TREEITEM, SPEC_REFRESH, SPEC_AVATAR, SPEC_PAGER, SPEC_SPLITVIEW, SPEC_SPLITPANE, SPEC_SPLITBODY, SPEC_TITLEBAR, SPEC_SCROLLBAR, SPEC_LOOPING, SPEC_DATEPICKER, SPEC_TIMEPICKER, SPEC_CALENDAR, SPEC_COLORPICKER, SPEC_COLHEADER, SPEC_COLITEM, SPEC_COMMANDBAR, SPEC_APPBARBUTTON, SPEC_APPBARTOGGLE, SPEC_APPBARSEP, SPEC_APPBARELEMENT, SPEC_GROUPHEADER, SPEC_NAVSLOT, SPEC_FRAME, SPEC_FONTICON, SPEC_RECTANGLE, SPEC_ELLIPSE, SPEC_LINE, SPEC_POLYLINE, SPEC_POLYGON, SPEC_PATH, SPEC_SEGMENTED, SPEC_SEGITEM, SPEC_SETTINGSCARD, SPEC_SETTINGSEXPANDER, SPEC_ROW, SPEC_COLUMN, SPEC_ICONBUTTON, SPEC_ICONTOGGLE, SPEC_ICONAPPBARBUTTON, SPEC_ICONAPPBARTOGGLE


class TreeNode(NamedTuple):
    text: str
    icon: str | None = None
    expanded: bool = False
    disabled: bool = False
    checked: bool = False
    children: tuple = ()
    unrealized: bool = False


class Tab(NamedTuple):
    icon: str | None = None
    label: str = ""
    closable: bool = True


class Segment(NamedTuple):
    text: str | None = None
    icon: str | None = None
    tip: str | None = None
    disabled: bool = False


class NavBadge(NamedTuple):
    mode: int = 0
    value: int = 0
    icon: str | None = None


class NavItem(NamedTuple):
    kind: int
    icon: str | None = None
    label: str | None = None
    expanded: bool = False
    unrealized: bool = False
    badge: NavBadge | None = None


def menusep():
    return menuitem()


sep = object()


def _menu(entries):
    items = []
    for entry in entries:
        if isinstance(entry, _El):
            items.append(entry)
        elif entry is sep:
            items.append(menuitem())
        else:
            entry = dict(entry)
            items.append(menuitem(entry.pop("label"), **entry))
    return menufly(*items)


def context_menu(el, entries):
    if not entries:
        return el
    el.kids.append(_menu(entries))
    return el


def popup(el, content):
    el.kids.append(content)
    return el


def container(*children, **kw):
    return _el(SPEC_CONTAINER, children, kw)


def text(*children, **kw):
    return _el(SPEC_TEXT, children, kw)


def button(*children, **kw):
    return _el(SPEC_BUTTON, children, kw)


def toggle(*children, **kw):
    return _el(SPEC_TOGGLE, children, kw)


def checkbox(*children, **kw):
    return _el(SPEC_CHECKBOX, children, kw)


def radio(*children, **kw):
    return _el(SPEC_RADIO, children, kw)


def toggleswitch(*children, **kw):
    return _el(SPEC_TOGGLESWITCH, children, kw)


def slider(*children, **kw):
    return _el(SPEC_SLIDER, children, kw)


def textbox(*children, **kw):
    return _el(SPEC_TEXTBOX, children, kw)


def scroll(*children, **kw):
    return _el(SPEC_SCROLL, children, kw)


def image(*children, **kw):
    return _el(SPEC_IMAGE, children, kw)


def progress(*children, **kw):
    return _el(SPEC_PROGRESS, children, kw)


def list(*children, **kw):
    return _el(SPEC_LIST, children, kw)


def tab(*children, **kw):
    return _el(SPEC_TAB, children, kw)


def card(*children, **kw):
    return _el(SPEC_CARD, children, kw)


def divider(*children, **kw):
    return _el(SPEC_DIVIDER, children, kw)


def canvas(*children, **kw):
    return _el(SPEC_CANVAS, children, kw)


def password(*children, **kw):
    return _el(SPEC_PASSWORD, children, kw)


def number(*children, **kw):
    return _el(SPEC_NUMBER, children, kw)


def link(*children, **kw):
    return _el(SPEC_LINK, children, kw)


def repeat(*children, **kw):
    return _el(SPEC_REPEAT, children, kw)


def progressring(*children, **kw):
    return _el(SPEC_PROGRESSRING, children, kw)


def badge(*children, **kw):
    return _el(SPEC_BADGE, children, kw)


def tooltip(*children, **kw):
    return _el(SPEC_TOOLTIP, children, kw)


def flyout(*children, **kw):
    return _el(SPEC_FLYOUT, children, kw)


def menufly(*children, **kw):
    return _el(SPEC_MENUFLY, children, kw)


def dropdown(*children, menu=None, **kw):
    kids = children + ((_menu(menu),) if menu else ())
    return _el(SPEC_DROPDOWN, kids, kw)


def split(*children, menu=None, **kw):
    kids = children + ((_menu(menu),) if menu else ())
    return _el(SPEC_SPLIT, kids, kw)


def combo(*children, **kw):
    return _el(SPEC_COMBO, children, kw)


def expander(*children, **kw):
    return _el(SPEC_EXPANDER, children, kw)


def exphead(*children, **kw):
    return _el(SPEC_EXPHEAD, children, kw)


def expbody(*children, **kw):
    return _el(SPEC_EXPBODY, children, kw)


def infobar(*children, **kw):
    return _el(SPEC_INFOBAR, children, kw)


def dialog(*children, **kw):
    return _el(SPEC_DIALOG, children, kw)


def dialogbody(*children, **kw):
    return _el(SPEC_DIALOGBODY, children, kw)


def menubar(*children, **kw):
    return _el(SPEC_MENUBAR, children, kw)


def menuitem(*children, **kw):
    return _el(SPEC_MENUITEM, children, kw)


def nav(*children, **kw):
    return _el(SPEC_NAV, children, kw)


def navitem(*children, **kw):
    return _el(SPEC_NAVITEM, children, kw)


def tabs(*children, **kw):
    return _el(SPEC_TABS, children, kw)


def tabitem(*children, **kw):
    return _el(SPEC_TABITEM, children, kw)


def listitem(*children, **kw):
    return _el(SPEC_LISTITEM, children, kw)


def listbox(*children, **kw):
    return _el(SPEC_LISTBOX, children, kw)


def gridview(*children, **kw):
    return _el(SPEC_GRIDVIEW, children, kw)


def repeater(*children, **kw):
    return _el(SPEC_REPEATER, children, kw)


def itemsview(*children, **kw):
    return _el(SPEC_ITEMSVIEW, children, kw)


def flip(*children, **kw):
    return _el(SPEC_FLIP, children, kw)


def pips(*children, **kw):
    return _el(SPEC_PIPS, children, kw)


def suggest(*children, **kw):
    return _el(SPEC_SUGGEST, children, kw)


def togglesplit(*children, menu=None, **kw):
    kids = children + ((_menu(menu),) if menu else ())
    return _el(SPEC_TOGGLESPLIT, kids, kw)


def radiogroup(*children, header=None, items=None, **kw):
    kids = ([text(header)] if header else []) + [radio(label) for label in items or ()]
    return _el(SPEC_RADIOGROUP, tuple(kids) + children, kw)


def rating(*children, **kw):
    return _el(SPEC_RATING, children, kw)


def selector(*children, **kw):
    return _el(SPEC_SELECTOR, children, kw)


def selectoritem(*children, **kw):
    return _el(SPEC_SELECTORITEM, children, kw)


def breadcrumb(*children, **kw):
    return _el(SPEC_BREADCRUMB, children, kw)


def crumb(*children, **kw):
    return _el(SPEC_CRUMB, children, kw)


def teachtip(*children, **kw):
    return _el(SPEC_TEACHTIP, children, kw)


def tree(*children, **kw):
    return _el(SPEC_TREE, children, kw)


def treeitem(*children, **kw):
    return _el(SPEC_TREEITEM, children, kw)


def refresh(*children, **kw):
    return _el(SPEC_REFRESH, children, kw)


def avatar(*children, **kw):
    return _el(SPEC_AVATAR, children, kw)


def pager(*children, **kw):
    return _el(SPEC_PAGER, children, kw)


def splitview(*children, **kw):
    return _el(SPEC_SPLITVIEW, children, kw)


def splitpane(*children, **kw):
    return _el(SPEC_SPLITPANE, children, kw)


def splitbody(*children, **kw):
    return _el(SPEC_SPLITBODY, children, kw)


def titlebar(*children, **kw):
    return _el(SPEC_TITLEBAR, children, kw)


def scrollbar(*children, **kw):
    return _el(SPEC_SCROLLBAR, children, kw)


def looping(*children, **kw):
    return _el(SPEC_LOOPING, children, kw)


def datepicker(*children, **kw):
    return _el(SPEC_DATEPICKER, children, kw)


def timepicker(*children, **kw):
    return _el(SPEC_TIMEPICKER, children, kw)


def calendar(*children, **kw):
    return _el(SPEC_CALENDAR, children, kw)


def colorpicker(*children, **kw):
    return _el(SPEC_COLORPICKER, children, kw)


def colheader(*children, **kw):
    return _el(SPEC_COLHEADER, children, kw)


def colitem(*children, **kw):
    return _el(SPEC_COLITEM, children, kw)


def commandbar(*children, **kw):
    return _el(SPEC_COMMANDBAR, children, kw)


def appbarbutton(*children, menu=None, **kw):
    kids = children + ((_menu(menu),) if menu else ())
    return _el(SPEC_APPBARBUTTON, kids, kw)


def appbartoggle(*children, **kw):
    return _el(SPEC_APPBARTOGGLE, children, kw)


def appbarsep(*children, **kw):
    return _el(SPEC_APPBARSEP, children, kw)


def appbarelement(*children, **kw):
    return _el(SPEC_APPBARELEMENT, children, kw)


def groupheader(*children, **kw):
    return _el(SPEC_GROUPHEADER, children, kw)


def navslot(*children, **kw):
    return _el(SPEC_NAVSLOT, children, kw)


def frame(*children, **kw):
    return _el(SPEC_FRAME, children, kw)


def fonticon(*children, **kw):
    return _el(SPEC_FONTICON, children, kw)


def rectangle(*children, **kw):
    return _el(SPEC_RECTANGLE, children, kw)


def ellipse(*children, **kw):
    return _el(SPEC_ELLIPSE, children, kw)


def line(*children, **kw):
    return _el(SPEC_LINE, children, kw)


def polyline(*children, **kw):
    return _el(SPEC_POLYLINE, children, kw)


def polygon(*children, **kw):
    return _el(SPEC_POLYGON, children, kw)


def path(*children, **kw):
    return _el(SPEC_PATH, children, kw)


def segmented(*children, **kw):
    return _el(SPEC_SEGMENTED, children, kw)


def segitem(*children, **kw):
    return _el(SPEC_SEGITEM, children, kw)


def settingscard(*children, **kw):
    return _el(SPEC_SETTINGSCARD, children, kw)


def settingsexpander(*children, **kw):
    return _el(SPEC_SETTINGSEXPANDER, children, kw)


def row(*children, **kw):
    return _el(SPEC_ROW, children, kw)


def column(*children, **kw):
    return _el(SPEC_COLUMN, children, kw)


def iconbutton(*children, **kw):
    return _el(SPEC_ICONBUTTON, children, kw)


def icontoggle(*children, **kw):
    return _el(SPEC_ICONTOGGLE, children, kw)


def iconappbarbutton(*children, menu=None, **kw):
    kids = children + ((_menu(menu),) if menu else ())
    return _el(SPEC_ICONAPPBARBUTTON, kids, kw)


def iconappbartoggle(*children, **kw):
    return _el(SPEC_ICONAPPBARTOGGLE, children, kw)
