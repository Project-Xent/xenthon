from dataclasses import dataclass, replace

import xenthon as xt

import common

HEROES = ["Auto", "Top", "Bottom"]


@dataclass(frozen=True)
class State:
    open: bool = False
    actions: int = 0
    reason: int = -1
    hero: int = 0
    unconstrained: bool = False


def update(s, msg):
    match msg:
        case "toggle":
            return replace(s, open=not s.open)
        case "action":
            return replace(s, actions=s.actions + 1)
        case ("close", r):
            return replace(s, open=False, reason=r)
        case "hero":
            return replace(s, hero=(s.hero + 1) % len(HEROES))
        case ("unconstrain", v):
            return replace(s, unconstrained=v)
    return s


def hero_banner():
    banner = xt.column(xt.text("HERO BANNER", fontsize=12, fontweight="semi_bold"), p=12, items="center")
    return xt.navslot(xt.styled(banner, bg=0x0078D433), key="hero", tipslot="hero")


def view(s):
    return xt.column(
        common.header("TeachingTip", "A lightweight teaching surface with subtitle, action, and close affordances."),
        common.example("TeachingTip with HeroContent, custom Content, and ShouldConstrainToRootBounds.", common.demo(
            xt.column(
                xt.row(
                    xt.button("Hide tip" if s.open else "Show tip", on_invoke="toggle"),
                    xt.button(f"Hero: {HEROES[s.hero]}", on_invoke="hero"),
                    gap=8,
                ),
                xt.checkbox("Unconstrained to window bounds", checked=s.unconstrained, on_change=lambda v: ("unconstrain", v)),
                gap=8,
            ), "Tip is open." if s.open else "Tip is closed.",
        )),
        xt.teachtip(
            "Welcome to FluXent",
            hero_banner(),
            xt.text("Custom body content inside MainContentPresenter.", fontsize=12),
            open=s.open, subtitle="Explore the WinUI 3 control gallery.", icon="Lightbulb", action="Got it",
            actionaccent=True, untargeted=True, constrain=not s.unconstrained, heroplacement=HEROES[s.hero].lower(),
            on_invoke="action", on_close=lambda r: ("close", r),
        ),
        common.example("Tip events.", common.card(
            xt.text(f"Action clicks: {s.actions}. Last close reason: {s.reason}.", fontsize=13),
        )),
        gap=20, items="stretch",
    )
