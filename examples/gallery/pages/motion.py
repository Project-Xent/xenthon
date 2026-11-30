from dataclasses import dataclass, replace

import xenthon as xt

import common

TITLES = ["Alpha", "Beta", "Gamma", "Delta"]

OPACITY, TRANSLATE_X, TRANSLATE_Y, SCALE_X, SCALE_Y, ROTATION, BACKGROUND, BORDER_COLOR, CORNER_RADIUS = (1 << n for n in range(9))
TRANSLATE = TRANSLATE_X | TRANSLATE_Y
SCALE = SCALE_X | SCALE_Y
ALL = 0x1FF

Theme = xt.ThemeTransitionKind
Nav = xt.NavTransitionKind
Conn = xt.ConnectedKind


@dataclass(frozen=True)
class State:
    imp_mask: int = ALL
    imp_step: int = 0
    theme_kind: Theme = Theme.ENTRANCE
    item_ids: tuple = (1, 2, 3)
    item_next: int = 4
    frame_kind: Nav = Nav.SLIDE_RIGHT
    frame_page: int = 0
    frame_back: bool = False
    conn_kind: Conn = Conn.GRAVITY
    conn_detail: bool = False
    reduced_override: int = -1


def update(s, msg):
    match msg:
        case ("imp_mask", m):
            return replace(s, imp_mask=s.imp_mask ^ m)
        case ("imp_state", step):
            return replace(s, imp_step=step)
        case ("theme_kind", k):
            return replace(s, theme_kind=k)
        case "item_add":
            if len(s.item_ids) >= 8:
                return s
            return replace(s, item_ids=s.item_ids + (s.item_next,), item_next=s.item_next + 1)
        case "item_remove":
            return replace(s, item_ids=s.item_ids[:-1])
        case "item_shuffle":
            return replace(s, item_ids=s.item_ids[1:] + s.item_ids[:1]) if len(s.item_ids) >= 2 else s
        case ("frame_kind", k):
            return replace(s, frame_kind=k)
        case ("frame_step", delta):
            return replace(s, frame_back=delta < 0, frame_page=(s.frame_page + (3 if delta < 0 else 1)) % 4)
        case ("conn_kind", k):
            return replace(s, conn_kind=k)
        case "conn_toggle":
            return replace(s, conn_detail=not s.conn_detail)
        case ("reduced", v):
            xt.set_animations(v)
            return replace(s, reduced_override=v)
    return s


def pill(label, active, msg):
    return xt.button(label, style="accent" if active else "standard", on_invoke=msg)


def rgba(r, g, b, a):
    return (r << 24) | (g << 16) | (b << 8) | a


def implicit_style(step):
    if step == 1:
        return dict(opacity=0.72, tx=110, ty=0, sx=1.12, sy=1.12, rot=0,
                    bg=rgba(0xC2, 0x39, 0xB3, 0xCC), border=rgba(0xFF, 0x8C, 0x00, 0xFF), radius=18)
    if step == 2:
        return dict(opacity=0.95, tx=210, ty=8, sx=0.92, sy=0.92, rot=8,
                    bg=rgba(0x00, 0x82, 0x72, 0xD8), border=rgba(0x50, 0xE6, 0xFF, 0xFF), radius=28)
    return dict(opacity=1.0, tx=0, ty=0, sx=1.0, sy=1.0, rot=0,
                bg=rgba(0x00, 0x78, 0xD4, 0xCC), border=rgba(0x60, 0xCD, 0xFF, 0xFF), radius=8)


def implicit_section(s):
    masks = xt.row(
        pill("Opacity", s.imp_mask & OPACITY != 0, ("imp_mask", OPACITY)),
        pill("Translate", s.imp_mask & TRANSLATE_X != 0, ("imp_mask", TRANSLATE)),
        pill("Scale", s.imp_mask & SCALE_X != 0, ("imp_mask", SCALE)),
        pill("Rotation", s.imp_mask & ROTATION != 0, ("imp_mask", ROTATION)),
        pill("Brush", s.imp_mask & BACKGROUND != 0, ("imp_mask", BACKGROUND | BORDER_COLOR)),
        pill("Radius", s.imp_mask & CORNER_RADIUS != 0, ("imp_mask", CORNER_RADIUS)),
        gap=6, wrap="wrap",
    )
    targets = xt.row(
        pill("State A", s.imp_step == 0, ("imp_state", 0)),
        pill("State B", s.imp_step == 1, ("imp_state", 1)),
        pill("State C", s.imp_step == 2, ("imp_state", 2)),
        gap=8,
    )
    target = xt.motion(
        xt.styled(
            xt.card(xt.text("Implicit Target", fontsize=13, fontweight="semi_bold"), w=180, h=64, px=14, py=10, items="center"),
            **implicit_style(s.imp_step),
        ),
        implicit_mask=s.imp_mask,
    )
    return common.example("Implicit Property Transitions (click states rapidly to verify mid-flight retargeting)",
                          xt.column(masks, targets, target, gap=10))


def enter_exit_section(s):
    modes = xt.row(
        pill("Entrance", s.theme_kind == Theme.ENTRANCE, ("theme_kind", Theme.ENTRANCE)),
        pill("AddDelete", s.theme_kind == Theme.ADD_DELETE, ("theme_kind", Theme.ADD_DELETE)),
        pill("Content", s.theme_kind == Theme.CONTENT, ("theme_kind", Theme.CONTENT)),
        pill("Reorder", s.theme_kind == Theme.REORDER, ("theme_kind", Theme.REORDER)),
        pill("Popup", s.theme_kind == Theme.POPUP, ("theme_kind", Theme.POPUP)),
        gap=6, wrap="wrap",
    )
    actions = xt.row(
        xt.button("Add item", on_invoke="item_add"),
        xt.button("Remove last", on_invoke="item_remove"),
        xt.button("Shift order", on_invoke="item_shuffle"),
        gap=8,
    )
    items = [
        xt.motion(
            xt.card(xt.text(f"Item #{item_id}", fontsize=13), key=f"motion-item-{item_id}", px=12, py=8),
            enter_exit=s.theme_kind,
        )
        for item_id in s.item_ids
    ]
    return common.example("Enter, Exit & Reorder Theme Transitions (with PVL stagger & unloading ghost storage)", xt.column(
        modes, actions, xt.row(*items, gap=8, wrap="wrap"), gap=10,
    ))


def frame_section(s):
    kinds = xt.row(
        pill("Entrance", s.frame_kind == Nav.ENTRANCE, ("frame_kind", Nav.ENTRANCE)),
        pill("SlideRight", s.frame_kind == Nav.SLIDE_RIGHT, ("frame_kind", Nav.SLIDE_RIGHT)),
        pill("SlideLeft", s.frame_kind == Nav.SLIDE_LEFT, ("frame_kind", Nav.SLIDE_LEFT)),
        pill("SlideBottom", s.frame_kind == Nav.SLIDE_BOTTOM, ("frame_kind", Nav.SLIDE_BOTTOM)),
        pill("DrillIn", s.frame_kind == Nav.DRILL_IN, ("frame_kind", Nav.DRILL_IN)),
        pill("Suppress", s.frame_kind == Nav.SUPPRESS, ("frame_kind", Nav.SUPPRESS)),
        gap=6, wrap="wrap",
    )
    nav = xt.row(
        xt.button("Back", on_invoke=("frame_step", -1)),
        xt.button("Next page", style="accent", on_invoke=("frame_step", 1)),
        gap=8,
    )
    idx = s.frame_page & 3
    subpage = xt.card(
        xt.text(f"Subpage {TITLES[idx]}", fontsize=16, fontweight="semi_bold"),
        xt.text("Direction: Back" if s.frame_back else "Direction: Forward", fontsize=12),
        key=f"sub-{idx}", gap=4, px=16, py=14,
    )
    frame = xt.frame(subpage, w=480, h=90, transition=s.frame_kind, is_back=s.frame_back, page_key=idx + 1)
    return common.example("Frame NavigationTransitionInfo (all 6 WinUI transition kinds & Back direction)",
                          xt.column(kinds, nav, frame, gap=10))


def connected_section(s):
    modes = xt.row(
        pill("Gravity", s.conn_kind == Conn.GRAVITY, ("conn_kind", Conn.GRAVITY)),
        pill("Direct", s.conn_kind == Conn.DIRECT, ("conn_kind", Conn.DIRECT)),
        pill("Basic", s.conn_kind == Conn.BASIC, ("conn_kind", Conn.BASIC)),
        xt.button("Collapse" if s.conn_detail else "Expand detail", style="accent", on_invoke="conn_toggle"),
        key="conn-modes", gap=6,
    )
    hero = xt.connected(
        xt.styled(
            xt.card(xt.text("Hero", fontsize=13, fontweight="semi_bold"),
                    w=200 if s.conn_detail else 96, h=100 if s.conn_detail else 64, px=12, py=10),
            bg=rgba(0x00, 0x78, 0xD4, 0xE0), radius=10,
        ),
        "motion-hero", s.conn_kind,
    )
    if s.conn_detail:
        content = xt.row(
            xt.connected_coord(
                xt.column(
                    xt.text("Coordinated Details", fontsize=15, fontweight="semi_bold"),
                    xt.text("Flies along alongside the hero element", fontsize=12),
                    w=220, gap=4,
                ),
                "motion-hero",
            ),
            hero,
            key="conn-detail", gap=24, py=18, items="center",
        )
    else:
        content = xt.row(
            hero,
            xt.text("Thumbnail state - select a mode and click Expand detail", fontsize=12),
            key="conn-thumb", gap=16, py=18, items="center",
        )
    return common.example("Connected Animation (Gravity dip & shadow, Direct, Basic + coordinated elements)",
                          xt.column(modes, content, gap=10))


def reduced_section(s):
    enabled = xt.animations_enabled()
    return common.example("Reduced Motion (UISettings.AnimationsEnabled)", xt.row(
        pill("System", s.reduced_override < 0, ("reduced", -1)),
        pill("Force Off", s.reduced_override == 0, ("reduced", 0)),
        pill("Force On", s.reduced_override == 1, ("reduced", 1)),
        common.output("Active: Enabled" if enabled else "Active: Reduced Motion (Disabled)"),
        gap=8, items="center",
    ))


def view(s):
    return xt.column(
        common.header("Motion", "Implicit property transitions, enter/exit/reorder theme transitions, Frame NavigationTransitionInfo, ConnectedAnimation, and UISettings.AnimationsEnabled."),
        implicit_section(s),
        enter_exit_section(s),
        frame_section(s),
        connected_section(s),
        reduced_section(s),
        gap=20, items="stretch",
    )
