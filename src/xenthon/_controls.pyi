from collections.abc import Callable, Mapping, Sequence
from enum import IntEnum
from typing import Any, Final, Generic, Literal, NamedTuple, TypeVar

from ._reconcile import KeyEvent, KeyMod, ScrollPos, SelRange, LinearGrad, Dl, selranges_has, selranges_count

Msg = TypeVar("Msg")
Sub = TypeVar("Sub")


class El(Generic[Msg]): ...


class Items(Generic[Msg]): ...


class TreeNode(NamedTuple):
    text: str
    icon: str | None = ...
    expanded: bool = ...
    disabled: bool = ...
    checked: bool = ...
    children: tuple[TreeNode, ...] = ...
Sep = object
sep: Final[Sep]
def menusep() -> El[Any]: ...
def context_menu(el: El[Msg], entries: Sequence[Mapping[str, Any] | Sep | El[Msg]], /) -> El[Msg]: ...
def items(count: int, item: Callable[[int], El[Msg]], /) -> Items[Msg]: ...
def map_msg(f: Callable[[Sub], Msg], el: El[Sub], /) -> El[Msg]: ...
def memo(key: object, revision: object, build: Callable[[], El[Msg]], /) -> El[Msg]: ...
def static(key: object, build: Callable[[], El[Msg]], /) -> El[Msg]: ...
def region(key: object, build: Callable[[], El[Msg]], /) -> El[Msg]: ...
def invalidate(key: object, /) -> bool: ...
def set_backdrop(backdrop: Backdrop | int, /) -> bool: ...
def image_source(path: str, /) -> int: ...
def animations_enabled() -> bool: ...
def set_animations(mode: int, /) -> None: ...
def styled(el: El[Msg], *, bg: int | None = None, border: int | None = None, radius: float | None = None, border_w: float | None = None, opacity: float | None = None, tx: float | None = None, ty: float | None = None, sx: float | None = None, sy: float | None = None, rot: float | None = None) -> El[Msg]: ...
def motion(el: El[Msg], *, implicit_mask: int = 0, opacity_dur: float = 0, transform_dur: float = 0, brush_dur: float = 0, enter_exit: ThemeTransitionKind | int | None = None) -> El[Msg]: ...
def connected(el: El[Msg], key: str, kind: ConnectedKind | int, /) -> El[Msg]: ...
def connected_coord(el: El[Msg], key: str, /) -> El[Msg]: ...
def nav_transition(prev: int, next: int, mode: NavPaneMode | int, /) -> int: ...
def set_backdrop(backdrop: Backdrop | int, /) -> bool: ...
def nav_transition(prev: int, next: int, mode: NavPaneMode | int, /) -> int: ...


class A11y:
    def __init__(
        self,
        *,
        name: str | None = None,
        id: str | None = None,
        help: str | None = None,
        desc: str | None = None,
        status: str | None = None,
        item: str | None = None,
        ctype: str | None = None,
        accel: str | None = None,
        key: str | None = None,
        landmark: Landmark | Literal["none", "custom", "form", "main", "navigation", "search"] | None = None,
        landname: str | None = None,
        live: LiveSetting | Literal["off", "polite", "assertive"] | None = None,
        heading: HeadingLevel | Literal["none", "level1", "level2", "level3", "level4", "level5", "level6", "level7", "level8", "level9"] | None = None,
        view: AccessView | Literal["content", "control", "raw"] | None = None,
        required: bool | None = None,
        valid: bool | None = None,
        peripheral: bool | None = None,
        dialog: bool | None = None,
        pos: int | None = None,
        size: int | None = None,
        level: int | None = None,
        culture: int | None = None,
        label: str | None = None,
        described: str | None = None,
        flowsto: str | None = None,
        flowsfrom: str | None = None,
        controls: str | None = None,
    ) -> None: ...


class Direction(IntEnum):
    INHERIT: int
    LTR: int
    RTL: int


class FlexAlign(IntEnum):
    AUTO: int
    START: int
    END: int
    CENTER: int
    STRETCH: int
    BASELINE: int


class FlexJustify(IntEnum):
    START: int
    END: int
    CENTER: int
    SPACE_BETWEEN: int
    SPACE_AROUND: int
    SPACE_EVENLY: int


class FlexWrap(IntEnum):
    NO_WRAP: int
    WRAP: int


class AccessView(IntEnum):
    CONTENT: int
    CONTROL: int
    RAW: int


class AppBarMode(IntEnum):
    COMPACT: int
    MINIMAL: int
    HIDDEN: int


class BadgeMode(IntEnum):
    DOT: int
    NUMBER: int
    ICON: int


class ButtonStyle(IntEnum):
    STANDARD: int
    SUBTLE: int
    TEXT: int
    ACCENT: int


class CalendarMode(IntEnum):
    SINGLE: int
    NONE: int
    MULTIPLE: int


class Clock(IntEnum):
    SYSTEM: int
    H12: int
    H24: int


class ConnectedKind(IntEnum):
    GRAVITY: int
    DIRECT: int
    BASIC: int


class DialogButton(IntEnum):
    NONE: int
    PRIMARY: int
    SECONDARY: int
    CLOSE: int


class DropOperation(IntEnum):
    NONE: int
    COPY: int
    MOVE: int
    LINK: int


class ElementLabel(IntEnum):
    DEFAULT: int
    COLLAPSED: int


class FillRule(IntEnum):
    EVENODD: int
    NONZERO: int


class FontWeight(IntEnum):
    INHERIT: int
    THIN: int
    EXTRA_LIGHT: int
    LIGHT: int
    REGULAR: int
    MEDIUM: int
    SEMI_BOLD: int
    BOLD: int
    EXTRA_BOLD: int
    BLACK: int


class HeadingLevel(IntEnum):
    NONE: int
    LEVEL1: int
    LEVEL2: int
    LEVEL3: int
    LEVEL4: int
    LEVEL5: int
    LEVEL6: int
    LEVEL7: int
    LEVEL8: int
    LEVEL9: int


class ImageStretch(IntEnum):
    NONE: int
    FILL: int
    UNIFORM: int
    UNIFORM_TO_FILL: int


class InfoBarSeverity(IntEnum):
    INFORMATIONAL: int
    SUCCESS: int
    WARNING: int
    ERROR: int


class KeyCode(IntEnum):
    NONE: int
    BACKSPACE: int
    TAB: int
    ENTER: int
    SHIFT: int
    CONTROL: int
    ALT: int
    META: int
    CAPS_LOCK: int
    ESCAPE: int
    SPACE: int
    PAGE_UP: int
    PAGE_DOWN: int
    END: int
    HOME: int
    LEFT: int
    UP: int
    RIGHT: int
    DOWN: int
    INSERT: int
    DELETE: int
    D0: int
    D1: int
    D2: int
    D3: int
    D4: int
    D5: int
    D6: int
    D7: int
    D8: int
    D9: int
    A: int
    B: int
    C: int
    D: int
    E: int
    F: int
    G: int
    H: int
    I: int
    J: int
    K: int
    L: int
    M: int
    N: int
    O: int
    P: int
    Q: int
    R: int
    S: int
    T: int
    U: int
    V: int
    W: int
    X: int
    Y: int
    Z: int
    NUMPAD0: int
    NUMPAD1: int
    NUMPAD2: int
    NUMPAD3: int
    NUMPAD4: int
    NUMPAD5: int
    NUMPAD6: int
    NUMPAD7: int
    NUMPAD8: int
    NUMPAD9: int
    MULTIPLY: int
    ADD: int
    SUBTRACT: int
    DECIMAL: int
    DIVIDE: int
    F1: int
    F2: int
    F3: int
    F4: int
    F5: int
    F6: int
    F7: int
    F8: int
    F9: int
    F10: int
    F11: int
    F12: int
    MINUS: int
    EQUAL: int
    BRACKET_LEFT: int
    BRACKET_RIGHT: int
    BACKSLASH: int
    SEMICOLON: int
    QUOTE: int
    COMMA: int
    PERIOD: int
    SLASH: int
    GRAVE: int


class LabelPosition(IntEnum):
    BOTTOM: int
    RIGHT: int
    COLLAPSED: int


class Landmark(IntEnum):
    NONE: int
    CUSTOM: int
    FORM: int
    MAIN: int
    NAVIGATION: int
    SEARCH: int


class LineCap(IntEnum):
    FLAT: int
    ROUND: int
    SQUARE: int
    TRIANGLE: int


class LineJoin(IntEnum):
    MITER: int
    BEVEL: int
    ROUND: int


class ListSelMode(IntEnum):
    SINGLE: int
    NONE: int
    MULTIPLE: int
    EXTENDED: int


class LiveSetting(IntEnum):
    OFF: int
    POLITE: int
    ASSERTIVE: int


class NavBackButton(IntEnum):
    AUTO: int
    VISIBLE: int
    COLLAPSED: int


class NavKind(IntEnum):
    ITEM: int
    HEADER: int
    SEPARATOR: int
    FOOTER: int
    CHILD: int
    FOOTER_HEADER: int


class NavPaneMode(IntEnum):
    AUTO: int
    LEFT: int
    TOP: int
    LEFT_COMPACT: int
    LEFT_MINIMAL: int


class NavSlot(IntEnum):
    CONTENT: int
    HEADER: int
    CUSTOM: int
    FOOTER: int
    SEARCH: int
    PAGE_HEADER: int
    CONTENT_OVERLAY: int


class NavTitleBar(IntEnum):
    NONE: int
    COMPACT: int
    TALL: int


class NavTransitionKind(IntEnum):
    ENTRANCE: int
    SLIDE_RIGHT: int
    SLIDE_LEFT: int
    SLIDE_BOTTOM: int
    DRILL_IN: int
    SUPPRESS: int


class OverflowButton(IntEnum):
    AUTO: int
    VISIBLE: int
    COLLAPSED: int


class PagerButtonVis(IntEnum):
    VISIBLE: int
    HIDDEN_ON_EDGE: int
    HIDDEN: int


class PagerDisplayMode(IntEnum):
    AUTO: int
    COMBO_BOX: int
    NUMBER_BOX: int
    BUTTON_PANEL: int


class PipsNavVis(IntEnum):
    COLLAPSED: int
    VISIBLE: int
    ON_HOVER: int


class ProgressState(IntEnum):
    NORMAL: int
    PAUSED: int
    ERROR: int


class PullDirection(IntEnum):
    TOP_TO_BOTTOM: int
    LEFT_TO_RIGHT: int
    RIGHT_TO_LEFT: int
    BOTTOM_TO_TOP: int


class ScrollBarIndicator(IntEnum):
    NONE: int
    TOUCH: int
    MOUSE: int


class SliderSnap(IntEnum):
    STEP: int
    TICKS: int


class SortDirection(IntEnum):
    NONE: int
    ASCENDING: int
    DESCENDING: int


class Spectrum(IntEnum):
    HUE_SATURATION: int
    HUE_VALUE: int
    SATURATION_VALUE: int


class SplitViewDisplayMode(IntEnum):
    INLINE: int
    COMPACT_INLINE: int
    OVERLAY: int
    COMPACT_OVERLAY: int


class SplitViewPanePlacement(IntEnum):
    LEFT: int
    RIGHT: int


class StackDirection(IntEnum):
    COLUMN: int
    ROW: int


class Stretch(IntEnum):
    NONE: int
    FILL: int
    UNIFORM: int
    UNIFORM_TO_FILL: int


class TabNav(IntEnum):
    LOCAL: int
    CYCLE: int
    ONCE: int


class TeachingTipPlacement(IntEnum):
    AUTO: int
    TOP: int
    BOTTOM: int
    LEFT: int
    RIGHT: int
    TOP_RIGHT: int
    TOP_LEFT: int
    BOTTOM_RIGHT: int
    BOTTOM_LEFT: int
    LEFT_TOP: int
    LEFT_BOTTOM: int
    RIGHT_TOP: int
    RIGHT_BOTTOM: int
    CENTER: int


class TeachingTipTail(IntEnum):
    AUTO: int
    VISIBLE: int
    COLLAPSED: int


class TextAlign(IntEnum):
    LEFT: int
    CENTER: int
    RIGHT: int
    JUSTIFY: int


class TextTrim(IntEnum):
    NONE: int
    CHAR: int
    CHAR_ELLIPSIS: int
    WORD: int
    WORD_ELLIPSIS: int
    PATH_ELLIPSIS: int


class ThemeTransitionKind(IntEnum):
    NONE: int
    ENTRANCE: int
    ADD_DELETE: int
    CONTENT: int
    REORDER: int
    POPUP: int


class TickPlacement(IntEnum):
    INLINE: int
    TOP_LEFT: int
    BOTTOM_RIGHT: int
    OUTSIDE: int
    NONE: int


class TitleBarSlot(IntEnum):
    LEFT_HEADER: int
    CONTENT: int
    RIGHT_HEADER: int


class TreeSelMode(IntEnum):
    SINGLE: int
    NONE: int
    MULTIPLE: int


Key = KeyCode


def container(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def text(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fontsize: float | None = None,
    fontweight: FontWeight | Literal["inherit", "thin", "extra_light", "light", "regular", "medium", "semi_bold", "bold", "extra_bold", "black"] | None = None,
    textalign: TextAlign | Literal["left", "center", "right", "justify"] | None = None,
    fg: int | None = None,
    maxlines: int | None = None,
    trim: TextTrim | Literal["none", "char", "char_ellipsis", "word", "word_ellipsis", "path_ellipsis"] | None = None,
    textwrap: bool | None = None,
    selectable: bool | None = None,
    fontfamily: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def button(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    style: ButtonStyle | Literal["standard", "subtle", "text", "accent"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def toggle(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def checkbox(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    indeterminate: bool | None = None,
    threestate: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_state: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def radio(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def toggleswitch(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def slider(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    min: float | None = None,
    max: float | None = None,
    value: float | None = None,
    step: float | None = None,
    tick: float | None = None,
    tickplace: TickPlacement | Literal["inline", "top_left", "bottom_right", "outside", "none"] | None = None,
    snapsto: SliderSnap | Literal["step", "ticks"] | None = None,
    smallchange: float | None = None,
    largechange: float | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    range: bool | None = None,
    rangestart: float | None = None,
    rangeend: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[float], Msg] | None = None,
    on_range: Msg | Callable[[float, float], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def textbox(
    placeholder: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    multiline: bool | None = None,
    readonly: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[str], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def scroll(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def image(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    src: int | None = None,
    fit: ImageStretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    nl: float | None = None,
    nt: float | None = None,
    nr: float | None = None,
    nb: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_opened: Msg | None = None,
    on_failed: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def progress(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    min: float | None = None,
    max: float | None = None,
    value: float | None = None,
    indeterminate: bool | None = None,
    state: ProgressState | Literal["normal", "paused", "error"] | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    border_width: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def list(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    ncol: int | None = None,
    mode: ListSelMode | Literal["single", "none", "multiple", "extended"] | None = None,
    first: int | None = None,
    rectsel: bool | None = None,
    contentw: float | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    selranges: Sequence[SelRange | tuple[int, int]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_selectranges: Msg | Callable[[list[SelRange], int], Msg] | None = None,
    on_invoke: Msg | Callable[[int], Msg] | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    virtual: Items[Msg] | None = None,
    groups: tuple[Sequence[int], Callable[[int], El[Msg]]] | None = None,
    names: Sequence[str] | None = None,
) -> El[Msg]: ...


def tab(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def card(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def divider(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def canvas(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    dl: bytes | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def password(
    placeholder: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[str], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def number(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    value: float | None = None,
    min: float | None = None,
    max: float | None = None,
    step: float | None = None,
    hidespin: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[float], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def link(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    url: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def repeat(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    style: ButtonStyle | Literal["standard", "subtle", "text", "accent"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def progressring(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    min: float | None = None,
    max: float | None = None,
    value: float | None = None,
    indeterminate: bool | None = None,
    state: ProgressState | Literal["normal", "paused", "error"] | None = None,
    active: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def badge(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    badgemode: BadgeMode | Literal["dot", "number", "icon"] | None = None,
    value: int | None = None,
    icon: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def tooltip(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    open: bool | None = None,
    enabled: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def flyout(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    open: bool | None = None,
    enabled: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def menufly(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    open: bool | None = None,
    enabled: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def dropdown(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    style: ButtonStyle | Literal["standard", "subtle", "text", "accent"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    menu: Sequence[Mapping[str, Any] | Sep] | None = None,
) -> El[Msg]: ...


def split(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    style: ButtonStyle | Literal["standard", "subtle", "text", "accent"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    menu: Sequence[Mapping[str, Any] | Sep] | None = None,
) -> El[Msg]: ...


def combo(
    placeholder: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    text: str | None = None,
    editable: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_submit: Msg | Callable[[str], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str] | None = None,
) -> El[Msg]: ...


def expander(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    expanded: bool | None = None,
    contenth: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_toggle: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def exphead(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def expbody(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def infobar(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    message: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    severity: InfoBarSeverity | Literal["informational", "success", "warning", "error"] | None = None,
    closable: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_close: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def dialog(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    primary: str | None = None,
    secondary: str | None = None,
    close: str | None = None,
    contenth: float | None = None,
    default_button: DialogButton | Literal["none", "primary", "secondary", "close"] | None = None,
    open: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_close: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def dialogbody(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def menubar(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def menuitem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def nav(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    display: NavPaneMode | Literal["auto", "left", "top", "left_compact", "left_minimal"] | None = None,
    settings_visible: bool | None = None,
    pane_title: str | None = None,
    always_show_header: bool | None = None,
    back_button: NavBackButton | Literal["auto", "visible", "collapsed"] | None = None,
    back_enabled: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_backrequested: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[NavKind | tuple[NavKind, str | None, str | None]] | None = None,
    titlebar: NavTitleBar | None = None,
    title: str | None = None,
) -> El[Msg]: ...


def navitem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def tabs(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    addvisible: bool | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_close: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_move: Msg | Callable[[int, int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str | tuple[str | None, str]] | None = None,
) -> El[Msg]: ...


def tabitem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def listitem(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def listbox(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    ncol: int | None = None,
    mode: ListSelMode | Literal["single", "none", "multiple", "extended"] | None = None,
    first: int | None = None,
    rectsel: bool | None = None,
    contentw: float | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    selranges: Sequence[SelRange | tuple[int, int]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_selectranges: Msg | Callable[[list[SelRange], int], Msg] | None = None,
    on_invoke: Msg | Callable[[int], Msg] | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    virtual: Items[Msg] | None = None,
    groups: tuple[Sequence[int], Callable[[int], El[Msg]]] | None = None,
    names: Sequence[str] | None = None,
) -> El[Msg]: ...


def gridview(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    ncol: int | None = None,
    mode: ListSelMode | Literal["single", "none", "multiple", "extended"] | None = None,
    first: int | None = None,
    rectsel: bool | None = None,
    contentw: float | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    selranges: Sequence[SelRange | tuple[int, int]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_selectranges: Msg | Callable[[list[SelRange], int], Msg] | None = None,
    on_invoke: Msg | Callable[[int], Msg] | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    virtual: Items[Msg] | None = None,
    groups: tuple[Sequence[int], Callable[[int], El[Msg]]] | None = None,
    names: Sequence[str] | None = None,
) -> El[Msg]: ...


def repeater(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    ncol: int | None = None,
    mode: ListSelMode | Literal["single", "none", "multiple", "extended"] | None = None,
    first: int | None = None,
    rectsel: bool | None = None,
    contentw: float | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    virtual: Items[Msg] | None = None,
    groups: tuple[Sequence[int], Callable[[int], El[Msg]]] | None = None,
) -> El[Msg]: ...


def itemsview(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    ncol: int | None = None,
    mode: ListSelMode | Literal["single", "none", "multiple", "extended"] | None = None,
    invoked: bool | None = None,
    first: int | None = None,
    gap: float | None = None,
    contentw: float | None = None,
    x: float | None = None,
    y: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    selranges: Sequence[SelRange | tuple[int, int]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_selectranges: Msg | Callable[[list[SelRange], int], Msg] | None = None,
    on_invoke: Msg | Callable[[int], Msg] | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    virtual: Items[Msg] | None = None,
    groups: tuple[Sequence[int], Callable[[int], El[Msg]]] | None = None,
) -> El[Msg]: ...


def flip(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    sel: int | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def pips(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    maxvisible: int | None = None,
    nav: PipsNavVis | Literal["collapsed", "visible", "on_hover"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def suggest(
    placeholder: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    text: str | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[str], Msg] | None = None,
    on_query: Msg | Callable[[str, int], Msg] | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str] | None = None,
) -> El[Msg]: ...


def togglesplit(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    menu: Sequence[Mapping[str, Any] | Sep] | None = None,
) -> El[Msg]: ...


def radiogroup(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    ncol: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    header: str | None = None,
    items: Sequence[str] | None = None,
) -> El[Msg]: ...


def rating(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    value: float | None = None,
    max: float | None = None,
    text: str | None = None,
    placeholder: float | None = None,
    initial: int | None = None,
    clear: bool | None = None,
    readonly: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    enabled: bool | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_rating: Msg | Callable[[float, int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def selector(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str | tuple[str | None, str] | tuple[str | None, str, bool]] | None = None,
) -> El[Msg]: ...


def selectoritem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def breadcrumb(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_click: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str] | None = None,
) -> El[Msg]: ...


def crumb(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def teachtip(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    subtitle: str | None = None,
    icon: str | None = None,
    action: str | None = None,
    actionaccent: bool | None = None,
    close: str | None = None,
    placement: TeachingTipPlacement | Literal["auto", "top", "bottom", "left", "right", "top_right", "top_left", "bottom_right", "bottom_left", "left_top", "left_bottom", "right_top", "right_bottom", "center"] | None = None,
    untargeted: bool | None = None,
    lightdismiss: bool | None = None,
    tail: TeachingTipTail | Literal["auto", "visible", "collapsed"] | None = None,
    placementmargin: float | None = None,
    open: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_close: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def tree(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    itemh: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    mode: TreeSelMode | Literal["single", "none", "multiple"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | Callable[[int], Msg] | None = None,
    on_expand: Msg | Callable[[int, bool], Msg] | None = None,
    on_select: Msg | Callable[[int, bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[TreeNode] | None = None,
) -> El[Msg]: ...


def treeitem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    selected: bool | None = None,
    expanded: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def refresh(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    direction: PullDirection | Literal["top_to_bottom", "left_to_right", "right_to_left", "bottom_to_top"] | None = None,
    visualizer: float | None = None,
    threshold: float | None = None,
    refreshing: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_refresh: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def avatar(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    text: str | None = None,
    initials: str | None = None,
    src: int | None = None,
    badgeglyph: str | None = None,
    badgevalue: int | None = None,
    badgeimage: int | None = None,
    badgetext: str | None = None,
    group: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fit: ImageStretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def pager(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    sel: int | None = None,
    nitem: int | None = None,
    display: PagerDisplayMode | Literal["auto", "combo_box", "number_box", "button_panel"] | None = None,
    first: PagerButtonVis | Literal["visible", "hidden_on_edge", "hidden"] | None = None,
    prev: PagerButtonVis | Literal["visible", "hidden_on_edge", "hidden"] | None = None,
    next: PagerButtonVis | Literal["visible", "hidden_on_edge", "hidden"] | None = None,
    last: PagerButtonVis | Literal["visible", "hidden_on_edge", "hidden"] | None = None,
    prefix: str | None = None,
    suffix: str | None = None,
    hideends: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def splitview(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    open: bool | None = None,
    display: SplitViewDisplayMode | Literal["inline", "compact_inline", "overlay", "compact_overlay"] | None = None,
    placement: SplitViewPanePlacement | Literal["left", "right"] | None = None,
    openlen: float | None = None,
    compactlen: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_open: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def splitpane(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def splitbody(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def titlebar(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    subtitle: str | None = None,
    icon: str | None = None,
    showback: bool | None = None,
    backdisabled: bool | None = None,
    showtoggle: bool | None = None,
    integrate: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    enabled: bool | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_toggle: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def scrollbar(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    dir: StackDirection | Literal["column", "row"] | None = None,
    min: float | None = None,
    max: float | None = None,
    value: float | None = None,
    viewport: float | None = None,
    smallchange: float | None = None,
    largechange: float | None = None,
    indicator: ScrollBarIndicator | Literal["none", "touch", "mouse"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[float], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def looping(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    nitem: int | None = None,
    sel: int | None = None,
    itemh: float | None = None,
    itemw: float | None = None,
    wrap: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_select: Msg | Callable[[int], Msg] | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    items: Sequence[str] | None = None,
) -> El[Msg]: ...


def datepicker(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    header: str | None = None,
    date: int | None = None,
    minyear: int | None = None,
    maxyear: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_value: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def timepicker(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    header: str | None = None,
    time: int | None = None,
    clock: Clock | Literal["system", "h12", "h24"] | None = None,
    step: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_value: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def calendar(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    date: int | None = None,
    mode: CalendarMode | Literal["single", "none", "multiple"] | None = None,
    mindate: int | None = None,
    maxdate: int | None = None,
    firstday: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_date: Msg | Callable[[int, bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def colorpicker(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    color: int | None = None,
    alpha: bool | None = None,
    morebutton: bool | None = None,
    spectrum: Spectrum | Literal["hue_saturation", "hue_value", "saturation_value"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_value: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def colheader(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    x: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_scroll: Msg | Callable[[ScrollPos], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def colitem(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    minw: float | None = None,
    maxw: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    textalign: TextAlign | Literal["left", "center", "right", "justify"] | None = None,
    enabled: bool | None = None,
    resizable: bool | None = None,
    sort: SortDirection | Literal["none", "ascending", "descending"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_resize: Msg | Callable[[float], Msg] | None = None,
    on_fit: Msg | None = None,
    on_reorder: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def commandbar(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    open: bool | None = None,
    sticky: bool | None = None,
    mode: AppBarMode | Literal["compact", "minimal", "hidden"] | None = None,
    labels: LabelPosition | Literal["bottom", "right", "collapsed"] | None = None,
    more: OverflowButton | Literal["auto", "visible", "collapsed"] | None = None,
    dynamic: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_open: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def appbarbutton(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    labelpos: ElementLabel | Literal["default", "collapsed"] | None = None,
    accel: str | None = None,
    secondary: bool | None = None,
    order: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def appbartoggle(
    text: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    labelpos: ElementLabel | Literal["default", "collapsed"] | None = None,
    accel: str | None = None,
    checked: bool | None = None,
    secondary: bool | None = None,
    order: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def appbarsep(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    secondary: bool | None = None,
    order: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def groupheader(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def navslot(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    slot: NavSlot | Literal["content", "header", "custom", "footer", "search", "page_header", "content_overlay"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    titleslot: TitleBarSlot | Literal["left_header", "content", "right_header"] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def frame(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    transition: NavTransitionKind | Literal["entrance", "slide_right", "slide_left", "slide_bottom", "drill_in", "suppress"] | None = None,
    is_back: bool | None = None,
    page_key: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def fonticon(
    glyph: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fontfamily: str | None = None,
    fontsize: float | None = None,
    fontweight: FontWeight | Literal["inherit", "thin", "extra_light", "light", "regular", "medium", "semi_bold", "bold", "extra_bold", "black"] | None = None,
    fg: int | None = None,
    mirrorrtl: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def rectangle(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    rx: float | None = None,
    ry: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def ellipse(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def line(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    x1: float | None = None,
    y1: float | None = None,
    x2: float | None = None,
    y2: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def polyline(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    fillrule: FillRule | Literal["evenodd", "nonzero"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    points: Sequence[tuple[float, float]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def polygon(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    fillrule: FillRule | Literal["evenodd", "nonzero"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    points: Sequence[tuple[float, float]] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def path(
    data: str | El[Msg] | None = None,
    /,
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    fill: int | None = None,
    stroke: int | None = None,
    strokewidth: float | None = None,
    stretch: Stretch | Literal["none", "fill", "uniform", "uniform_to_fill"] | None = None,
    startcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    endcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    dashcap: LineCap | Literal["flat", "round", "square", "triangle"] | None = None,
    linejoin: LineJoin | Literal["miter", "bevel", "round"] | None = None,
    miterlimit: float | None = None,
    dashoffset: float | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    fillgrad: LinearGrad | None = None,
    strokegrad: LinearGrad | None = None,
    dasharray: Sequence[float] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def row(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def column(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    shrink: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    items: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    justify: FlexJustify | Literal["start", "end", "center", "space_between", "space_around", "space_evenly"] | None = None,
    gap: float | None = None,
    pl: float | None = None,
    pt: float | None = None,
    pr: float | None = None,
    pb: float | None = None,
    fill: bool | None = None,
    fitw: bool | None = None,
    fith: bool | None = None,
    wrap: FlexWrap | Literal["no_wrap", "wrap"] | None = None,
    drop: DropOperation | Literal["none", "copy", "move", "link"] | None = None,
    dragtext: str | None = None,
    dragfiles: str | None = None,
    flow: Direction | Literal["inherit", "ltr", "rtl"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    p: float | None = None,
    px: float | None = None,
    py: float | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    padding: tuple[float, float, float, float] | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_draghover: Msg | Callable[[bool], Msg] | None = None,
    on_dropfiles: Msg | Callable[[str], Msg] | None = None,
    on_droptext: Msg | Callable[[str], Msg] | None = None,
    on_dragcompleted: Msg | Callable[[int], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def iconbutton(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    icon: str | None = None,
    style: ButtonStyle | Literal["standard", "subtle", "text", "accent"] | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def icontoggle(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    enabled: bool | None = None,
    checked: bool | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    icon: str | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def iconappbarbutton(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    labelpos: ElementLabel | Literal["default", "collapsed"] | None = None,
    accel: str | None = None,
    secondary: bool | None = None,
    order: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_invoke: Msg | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...


def iconappbartoggle(
    *children: El[Msg] | None,
    key: int | str | None = None,
    focus: bool | int | str | None = None,
    w: float | None = None,
    h: float | None = None,
    grow: float | None = None,
    alignself: FlexAlign | Literal["auto", "start", "end", "center", "stretch", "baseline"] | None = None,
    ml: float | None = None,
    mt: float | None = None,
    mr: float | None = None,
    mb: float | None = None,
    tip: str | None = None,
    lang: str | None = None,
    icon: str | None = None,
    enabled: bool | None = None,
    labelpos: ElementLabel | Literal["default", "collapsed"] | None = None,
    accel: str | None = None,
    checked: bool | None = None,
    secondary: bool | None = None,
    order: int | None = None,
    tabstop: bool | None = None,
    tabindex: int | None = None,
    tabnav: TabNav | Literal["local", "cycle", "once"] | None = None,
    m: float | None = None,
    mx: float | None = None,
    my: float | None = None,
    margin: tuple[float, float, float, float] | None = None,
    a11y: A11y | None = None,
    on_change: Msg | Callable[[bool], Msg] | None = None,
    on_keydown: Msg | Callable[[KeyEvent], Msg | None] | None = None,
    on_keyup: Msg | Callable[[KeyEvent], Msg | None] | None = None,
) -> El[Msg]: ...
