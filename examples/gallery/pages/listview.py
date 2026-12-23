from dataclasses import dataclass, replace

import xenthon as xt

import common

FIRST_NAMES = ["Ada", "Grace", "Alan", "Edsger", "Donald", "Barbara", "John", "Ken", "Dennis", "Bjarne", "Anders", "Lin"]
LAST_NAMES = ["Lovelace", "Hopper", "Turing", "Dijkstra", "Knuth", "Liskov", "Backus", "Thompson", "Ritchie", "Stroustrup", "Hejlsberg", "Xu"]
WORDS = ["layout", "measures", "every", "realized", "row", "while", "the", "rest", "of", "the", "list", "uses", "an",
         "average", "so", "scrolling", "stays", "smooth", "even", "when", "heights", "vary"]

CONTACT_GROUPS = [0 if i % 9 == 8 else 2 + (i * 7) % 11 for i in range(26)]


def contact_group(index):
    rem = index
    for i, size in enumerate(CONTACT_GROUPS):
        if rem < size:
            return i
        rem -= size
    return 25


CONTACT_COUNT = min(sum(CONTACT_GROUPS), 256)
CONTACT_NAMES = [f"{chr(ord('A') + contact_group(i))}. {FIRST_NAMES[i % len(FIRST_NAMES)]} (#{i})" for i in range(CONTACT_COUNT)]


@dataclass(frozen=True)
class State:
    sel: int = -1
    multi_lead: int = -1
    multi_ranges: tuple = ()


def update(s, msg):
    match msg:
        case ("select", i):
            return replace(s, sel=i)
        case ("multi", i):
            return replace(s, multi_lead=i)
        case ("multi_ranges", ranges, lead):
            return replace(s, multi_ranges=tuple(ranges), multi_lead=lead)
        case ("multi_preset", set_preset):
            if set_preset:
                return replace(s, multi_ranges=(xt.SelRange(1, 3), xt.SelRange(6, 7)), multi_lead=6)
            return replace(s, multi_ranges=(), multi_lead=-1)
    return s


def list_row(i):
    first = FIRST_NAMES[i % len(FIRST_NAMES)]
    last = LAST_NAMES[(i // 7) % len(LAST_NAMES)]
    return xt.row(xt.text(str(i), w=64, fontsize=12), xt.text(f"{first} {last}"), gap=12)


def note_text(index):
    nwords = 3 + (index * 7) % 41
    text = " ".join(WORDS[(index + i * 5) % len(WORDS)] for i in range(nwords))
    return text[:496] + "."


def note_row(i):
    return xt.column(
        xt.text(f"Note {i}", fontweight="semi_bold"),
        xt.text(note_text(i), fontsize=13),
        gap=2, py=8, items="stretch",
    )


def contact_header(group):
    return xt.text(chr(ord("A") + group))


def contact_row(i):
    return xt.text(CONTACT_NAMES[i])


def _multi_summary(s):
    if not s.multi_ranges:
        if s.multi_lead >= 0:
            return f"Lead: row {s.multi_lead} | Selected: 0"
        return "Selection is control-retained; drag or click rows to read intervals."
    parts = [str(r.first) if r.first == r.last else f"{r.first}..{r.last}" for r in s.multi_ranges]
    return (
        f"Lead: {s.multi_lead} | Selected: {xt.selranges_count(s.multi_ranges)} | "
        f"Ranges: [{', '.join(parts)}] | contains(2): {xt.selranges_has(s.multi_ranges, 2)}"
    )


def view(s):
    status = f"Selected row: {s.sel}" if s.sel >= 0 else "Nothing selected yet."
    multi_status = _multi_summary(s)
    return xt.column(
        common.header("ListView", "A virtualized list: 100,000 rows, but only the viewport's worth of controls exist. Scrolling recycles rows in place."),
        common.example("Click a row to select it.", xt.column(
            xt.list(h=420, itemh=40, sel=s.sel, on_select=lambda i: ("select", i), virtual=xt.items(100000, list_row)),
            xt.text(status, fontsize=13),
            gap=12, items="stretch",
        )),
        common.example("SelectionMode Extended: Ctrl+click toggles, Shift+click ranges, Ctrl+A selects all. Drag from the empty area below the rows to box-select; Ctrl inverts, Shift extends.", xt.column(
            xt.list(
                h=600, itemh=40, mode="extended", rectsel=True,
                selranges=s.multi_ranges,
                on_select=lambda i: ("multi", i),
                on_selectranges=lambda ranges, lead: ("multi_ranges", ranges, lead),
                virtual=xt.items(12, list_row),
            ),
            xt.row(
                xt.button("Select [1..3, 6..7]", on_invoke=("multi_preset", True)),
                xt.button("Clear selection", on_invoke=("multi_preset", False)),
                gap=8,
            ),
            xt.text(multi_status, fontsize=13),
            gap=12, items="stretch",
        )),
        common.example("Variable-height rows: 10,000 notes measured as they are realized; resize the window to rewrap.", xt.list(
            h=360, sel=-1, virtual=xt.items(10000, note_row),
        )),
        common.example("Grouped with sticky headers: the current group's header stays pinned until the next one pushes it out.", xt.list(
            h=360, sel=-1, groups=(CONTACT_GROUPS, contact_header), names=CONTACT_NAMES, virtual=xt.items(0, contact_row),
        )),
        common.example("Multi-select without check boxes (NoMultiCheckBox).", xt.list(
            h=160, itemh=36, mode="multiple", multicheck=False, virtual=xt.items(6, list_row),
        )),
        gap=20, items="stretch",
    )
