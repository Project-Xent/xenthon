from dataclasses import dataclass

import xenthon as xt

import common

RAMP = [
    ("Caption — 12", 12, False),
    ("Body — 14", 14, False),
    ("Body Strong — 14 SemiBold", 14, True),
    ("Body Large — 18", 18, False),
    ("Subtitle — 20 SemiBold", 20, True),
    ("Title — 28 SemiBold", 28, True),
    ("Title Large — 40 SemiBold", 40, True),
    ("Display — 68 SemiBold", 68, True),
]


@dataclass(frozen=True)
class State:
    pass


def update(s, msg):
    return s


def ramp_row(label, size, strong):
    return xt.text(label, fontsize=size, fontweight="semi_bold" if strong else "regular")


def view(s):
    return xt.column(
        common.header("Typography", "The WinUI 3 type ramp, explicit font_family, and FontIcon."),
        common.card(*[ramp_row(*r) for r in RAMP], gap=10),
        common.example("Text with explicit font_family.", common.card(
            xt.text("Cascadia Code — Monospace sample", fontfamily="Cascadia Code", fontsize=16),
            xt.text("Consolas — Fallback monospace sample", fontfamily="Consolas", fontsize=16),
            xt.text("Georgia — Serif editorial sample", fontfamily="Georgia", fontsize=16),
            gap=8,
        )),
        common.example("FontIcon glyphs, sizes, colors, and RTL mirroring.", common.card(
            xt.row(
                xt.fonticon("Home"),
                xt.fonticon("Settings", a11y=xt.A11y(name="Settings icon")),
                xt.fonticon("Search"),
                xt.fonticon("Heart", fontsize=28, fg=0xC42B1CFF),
                xt.fonticon("Refresh", fontsize=28, fg=0x0078D4FF),
                xt.fonticon("", fontsize=24),
                xt.fonticon("Forward", mirrorrtl=True),
                gap=16, items="center", wrap="wrap",
            ),
        )),
        common.example("Multiline wrapping, truncation, and text selection.", common.card(
            xt.text(
                "Project Xent shapes DirectWrite paragraphs across scripts, wrapping cleanly inside responsive containers while preserving line metrics and baseline rhythm.",
                fontsize=14, textwrap=True,
            ),
            xt.text(
                "When vertical space is limited, setting max_lines to 2 with word_ellipsis truncates overflowing prose neatly at a word boundary without clipping stacked glyphs or descenders.",
                fontsize=14, textwrap=True, maxlines=2, trim="word_ellipsis",
            ),
            xt.text(
                "Selectable paragraph:\nDrag with the mouse or use Shift+Arrow keys and Ctrl+C to copy across multiple lines.",
                fontsize=14, textwrap=True, selectable=True,
            ),
            gap=12, items="stretch",
        )),
        common.example("Font style and decorations.", common.card(
            xt.text("Italic underlined sample", fontsize=16, fontstyle="italic", decorations=1),
            xt.text("Strikethrough sample", fontsize=16, decorations=2),
            gap=8,
        )),
        gap=20, items="stretch",
    )
