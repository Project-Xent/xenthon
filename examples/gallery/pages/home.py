import xenthon as xt

import common


def tile(icon, title, body):
    return common.card(
        xt.iconbutton(style="subtle", icon=icon, enabled=False, a11y=xt.A11y(name=title)),
        xt.text(title, fontsize=16, fontweight="semi_bold"),
        xt.text(body, fontsize=13),
        grow=1,
    )


def view():
    return xt.column(
        common.header("FluXent Gallery", "WinUI 3-style controls driven from Python — every page is a view function over one model."),
        xt.infobar("Welcome", message="Pick a control in the navigation pane; everything you see is reconciled per frame.", severity="success"),
        xt.row(
            tile("Send", "Elm loop", "Controls post messages; update() evolves the model; view() rebuilds."),
            tile("Sync", "Keyed diff", "The reconciler diffs the element tree and patches retained controls."),
            tile("Edit", "Plain Python", "Keyword arguments checked against each control's schema when the element is built."),
            gap=12, items="stretch", fill=True,
        ),
        gap=20, items="stretch",
    )
