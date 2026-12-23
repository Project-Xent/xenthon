from typing import NamedTuple
from enum import IntEnum

from xenthon import NavKind


class Page(IntEnum):
    home = 0
    sep = 1
    cat_basic = 2
    button = 3
    split = 4
    toggle_split = 5
    checkbox = 6
    color_picker = 7
    combo = 8
    radio = 9
    radio_buttons = 10
    rating = 11
    slider = 12
    toggle = 13
    cat_collections = 14
    flipview = 15
    gridview = 16
    items_view = 17
    listview = 18
    listbox = 19
    pull_refresh = 20
    details = 21
    tree_view = 22
    cat_datetime = 23
    calendar = 24
    date_picker = 25
    time_picker = 26
    looping = 27
    cat_layout = 28
    expander = 29
    settings_controls = 30
    split_view = 31
    pager = 32
    scroll_bar = 33
    cat_media = 34
    image = 35
    person_picture = 36
    shapes = 37
    motion = 38
    cat_menus = 39
    commandbar = 40
    menus = 41
    dialog = 42
    teaching_tip = 43
    cat_navigation = 44
    breadcrumb = 45
    navigation_view = 46
    segmented = 47
    selector_bar = 48
    tabview = 49
    cat_status = 50
    badge = 51
    infobar = 52
    progress = 53
    tooltip = 54
    cat_text = 55
    autosuggest = 56
    numberbox = 57
    typography = 58
    textbox = 59
    cat_windowing = 60
    title_bar = 61
    materials = 62
    drag_drop = 63
    settings = 64


class Entry(NamedTuple):
    page: Page
    kind: NavKind
    icon: str | None
    label: str | None
    blurb: str


ENTRIES = (
    Entry(Page.home, NavKind.ITEM, "Home", "Home", ""),
    Entry(Page.sep, NavKind.SEPARATOR, None, None, ""),
    Entry(Page.cat_basic, NavKind.ITEM, "CheckboxComposite", "Basic input", "Buttons, checkboxes, color picker, combos, radios, ratings, sliders, and switches."),
    Entry(Page.button, NavKind.CHILD, None, "Button", ""),
    Entry(Page.split, NavKind.CHILD, None, "SplitButton", ""),
    Entry(Page.toggle_split, NavKind.CHILD, None, "ToggleSplitButton", ""),
    Entry(Page.checkbox, NavKind.CHILD, None, "CheckBox", ""),
    Entry(Page.color_picker, NavKind.CHILD, None, "ColorPicker", ""),
    Entry(Page.combo, NavKind.CHILD, None, "ComboBox", ""),
    Entry(Page.radio, NavKind.CHILD, None, "RadioButton", ""),
    Entry(Page.radio_buttons, NavKind.CHILD, None, "RadioButtons", ""),
    Entry(Page.rating, NavKind.CHILD, None, "RatingControl", ""),
    Entry(Page.slider, NavKind.CHILD, None, "Slider", ""),
    Entry(Page.toggle, NavKind.CHILD, None, "ToggleSwitch", ""),
    Entry(Page.cat_collections, NavKind.ITEM, "TiltDown", "Collections", "FlipView, GridView, ItemsView, ListView, ListBox, PullToRefresh, details header, and TreeView."),
    Entry(Page.flipview, NavKind.CHILD, None, "FlipView", ""),
    Entry(Page.gridview, NavKind.CHILD, None, "GridView", ""),
    Entry(Page.items_view, NavKind.CHILD, None, "ItemsView", ""),
    Entry(Page.listview, NavKind.CHILD, None, "ListView", ""),
    Entry(Page.listbox, NavKind.CHILD, None, "ListBox", ""),
    Entry(Page.pull_refresh, NavKind.CHILD, None, "PullToRefresh", ""),
    Entry(Page.details, NavKind.CHILD, None, "Details header", ""),
    Entry(Page.tree_view, NavKind.CHILD, None, "TreeView", ""),
    Entry(Page.cat_datetime, NavKind.ITEM, "DateTime", "Date & time", "CalendarView, DatePicker, TimePicker, and the LoopingSelector beneath the pickers."),
    Entry(Page.calendar, NavKind.CHILD, None, "CalendarView", ""),
    Entry(Page.date_picker, NavKind.CHILD, None, "DatePicker", ""),
    Entry(Page.time_picker, NavKind.CHILD, None, "TimePicker", ""),
    Entry(Page.looping, NavKind.CHILD, None, "LoopingSelector", ""),
    Entry(Page.cat_layout, NavKind.ITEM, "PreviewLink", "Layout & scrolling", "Expander, SettingsCard, SplitView, PagerControl, and ScrollBar."),
    Entry(Page.expander, NavKind.CHILD, None, "Expander", ""),
    Entry(Page.settings_controls, NavKind.CHILD, None, "SettingsCard & Expander", ""),
    Entry(Page.split_view, NavKind.CHILD, None, "SplitView", ""),
    Entry(Page.pager, NavKind.CHILD, None, "PagerControl", ""),
    Entry(Page.scroll_bar, NavKind.CHILD, None, "ScrollBar", ""),
    Entry(Page.cat_media, NavKind.ITEM, "SlideShow", "Media & motion", "Images decoded through WIC, PersonPicture, vector shapes, Canvas, and motion."),
    Entry(Page.image, NavKind.CHILD, None, "Image", ""),
    Entry(Page.person_picture, NavKind.CHILD, None, "PersonPicture", ""),
    Entry(Page.shapes, NavKind.CHILD, None, "Shapes & Canvas", ""),
    Entry(Page.motion, NavKind.CHILD, None, "Motion", ""),
    Entry(Page.cat_menus, NavKind.ITEM, "Save", "Menus, dialogs & flyouts", "CommandBar, menus and links, ContentDialog, and TeachingTip."),
    Entry(Page.commandbar, NavKind.CHILD, None, "CommandBar", ""),
    Entry(Page.menus, NavKind.CHILD, None, "Menus & links", ""),
    Entry(Page.dialog, NavKind.CHILD, None, "ContentDialog", ""),
    Entry(Page.teaching_tip, NavKind.CHILD, None, "TeachingTip", ""),
    Entry(Page.cat_navigation, NavKind.ITEM, "GlobalNavButton", "Navigation", "BreadcrumbBar, NavigationView, Segmented, SelectorBar, and TabView."),
    Entry(Page.breadcrumb, NavKind.CHILD, None, "BreadcrumbBar", ""),
    Entry(Page.navigation_view, NavKind.CHILD, None, "NavigationView", ""),
    Entry(Page.segmented, NavKind.CHILD, None, "Segmented", ""),
    Entry(Page.selector_bar, NavKind.CHILD, None, "SelectorBar", ""),
    Entry(Page.tabview, NavKind.CHILD, None, "TabView", ""),
    Entry(Page.cat_status, NavKind.ITEM, "Info", "Status & info", "InfoBadge, InfoBar, progress, and tooltips."),
    Entry(Page.badge, NavKind.CHILD, None, "InfoBadge", ""),
    Entry(Page.infobar, NavKind.CHILD, None, "InfoBar", ""),
    Entry(Page.progress, NavKind.CHILD, None, "Progress", ""),
    Entry(Page.tooltip, NavKind.CHILD, None, "ToolTip", ""),
    Entry(Page.cat_text, NavKind.ITEM, "Font", "Text", "AutoSuggestBox, NumberBox, typography, and TextBox."),
    Entry(Page.autosuggest, NavKind.CHILD, None, "AutoSuggestBox", ""),
    Entry(Page.numberbox, NavKind.CHILD, None, "NumberBox", ""),
    Entry(Page.typography, NavKind.CHILD, None, "Typography", ""),
    Entry(Page.textbox, NavKind.CHILD, None, "TextBox", ""),
    Entry(Page.cat_windowing, NavKind.ITEM, "TaskView", "Windowing & system", "TitleBar, window materials, and drag and drop."),
    Entry(Page.title_bar, NavKind.CHILD, None, "TitleBar", ""),
    Entry(Page.materials, NavKind.CHILD, None, "Materials", ""),
    Entry(Page.drag_drop, NavKind.CHILD, None, "Drag and drop", ""),
    Entry(Page.settings, NavKind.FOOTER, "Settings", "Settings", ""),
)

ALIASES = (
    (Page.textbox, "PasswordBox"),
    (Page.progress, "ProgressBar"),
    (Page.progress, "ProgressRing"),
    (Page.flipview, "PipsPager"),
    (Page.menus, "HyperlinkButton"),
    (Page.menus, "MenuBar"),
    (Page.menus, "MenuFlyout"),
    (Page.pull_refresh, "RefreshContainer"),
    (Page.settings_controls, "SettingsExpander"),
)
