import winreg

import xenthon as xt

import common


def system_dark():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
            return winreg.QueryValueEx(key, "AppsUseLightTheme")[0] == 0
    except OSError:
        return False


def section(title, body, extra=None):
    return common.card(
        xt.text(title, fontsize=16, fontweight="semi_bold"),
        xt.text(body, fontsize=13),
        extra,
        gap=4,
    )


def view(rtl, top_nav):
    dark = system_dark()
    return xt.column(
        common.header("Settings", "About this gallery and its environment."),
        section("App theme", f"Following the system theme: {'Dark' if dark else 'Light'} (set at startup)."),
        section("Layout direction", "Mirrors the whole window, as an Arabic or Hebrew UI would.",
                xt.checkbox("Right to left", checked=rtl, on_change=lambda v: ("rtl", v))),
        section("Navigation style", "Moves the navigation pane to the top of the window.",
                xt.checkbox("Top navigation", checked=top_nav, on_change=lambda v: ("top_nav", v))),
        section("About", "FluXent Gallery — xenthon, the Python binding over retained controls.",
                xt.link("Source code", url="https://github.com/Project-Xent")),
        gap=20, items="stretch",
    )
