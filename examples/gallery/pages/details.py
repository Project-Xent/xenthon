from dataclasses import dataclass, replace

import xenthon as xt

import common

COLS = 4
CELL_PAD = 8
HEADERS = ["Name", "Date modified", "Type", "Size"]

DATA = [
    (("Assets", "2026/10/02 14:21", "File folder", ""), -1),
    (("Builds", "2026/11/12 09:03", "File folder", ""), -1),
    (("design-notes.md", "2026/11/14 22:47", "Markdown Source", "18 KB"), 18),
    (("gallery.png", "2026/09/30 11:15", "PNG File", "412 KB"), 412),
    (("installer.exe", "2026/11/15 08:30", "Application", "818 KB"), 818),
    (("LICENSE", "2026/08/14 10:00", "File", "1 KB"), 1),
    (("notes.txt", "2026/07/21 16:42", "Text Document", "3 KB"), 3),
    (("palette.json", "2026/10/18 13:05", "JSON Source File", "6 KB"), 6),
    (("release.zip", "2026/11/14 23:59", "Compressed Folder", "1,154 KB"), 1154),
    (("roadmap.docx", "2026/06/02 09:12", "Microsoft Word Doc", "54 KB"), 54),
    (("screenshot-2.png", "2026/11/01 20:40", "PNG File", "980 KB"), 980),
    (("theme.xaml", "2026/05/11 18:27", "XAML File", "22 KB"), 22),
]


@dataclass(frozen=True)
class State:
    sort: int = 0
    desc: bool = False
    order: tuple = (0, 1, 2, 3)
    widths: tuple = (260.0, 200.0, 160.0, 120.0)


def fit_width(col):
    longest = max([len(HEADERS[col])] + [len(row[0][col]) for row in DATA])
    return longest * 7.0 + 36.0 + 12.0


def with_width(widths, col, value):
    return tuple(value if i == col else w for i, w in enumerate(widths))


def reorder(order, col, to):
    if col not in order or not 0 <= to < COLS:
        return order
    moved = [c for c in order if c != col]
    moved.insert(to, col)
    return tuple(moved)


def update(s, msg):
    match msg:
        case ("sort", col):
            return replace(s, desc=not s.desc if s.sort == col else False, sort=col)
        case ("resize", col, w):
            return replace(s, widths=with_width(s.widths, col, w))
        case ("fit", col):
            return replace(s, widths=with_width(s.widths, col, fit_width(col)))
        case ("reorder", col, to):
            return replace(s, order=reorder(s.order, col, to))
    return s


def sorted_rows(s):
    key = (lambda r: r[1]) if s.sort == 3 else (lambda r: r[0][s.sort])
    return sorted(DATA, key=key, reverse=s.desc)


def column(s, col):
    if s.sort != col:
        direction = "none"
    else:
        direction = "descending" if s.desc else "ascending"
    return xt.colitem(
        HEADERS[col], w=s.widths[col], sort=direction,
        on_invoke=("sort", col),
        on_resize=lambda w: ("resize", col, w),
        on_fit=("fit", col),
        on_reorder=lambda to: ("reorder", col, to),
    )


def details_row(s, rows, index):
    cells = []
    for col in s.order:
        cells.append(xt.text(rows[index][0][col], w=s.widths[col] - CELL_PAD, ml=CELL_PAD,
                             fontsize=12 if col > 0 else 14, textwrap=False, trim="char"))
    return xt.row(*cells, items="center")


def view(s):
    rows = sorted_rows(s)
    header = xt.row(xt.colheader(*[column(s, col) for col in s.order]), padding=(16, 0, 12, 0), fill=False)
    return xt.column(
        common.header("Details header", "File Explorer's column header over a list, as Files builds it."),
        common.example("Click a header to sort, drag a divider to resize, double-click it to fit, drag a header to reorder.", xt.list(
            header, h=420, itemh=36, virtual=xt.items(len(rows), lambda i: details_row(s, rows, i)),
        )),
        gap=20, items="stretch",
    )
