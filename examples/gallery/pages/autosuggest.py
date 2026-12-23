from dataclasses import dataclass, replace

import xenthon as xt

import common

CITIES = [
    "Amsterdam", "Athens", "Auckland", "Bangkok", "Barcelona", "Beijing", "Berlin", "Boston", "Brussels", "Budapest",
    "Cairo", "Chicago", "Dublin", "Helsinki", "Istanbul", "Jakarta", "Lisbon", "London", "Madrid", "Melbourne",
    "Mumbai", "Munich", "Nairobi", "Oslo", "Paris", "Prague", "Rome", "Seattle", "Seoul", "Shanghai",
    "Singapore", "Stockholm", "Sydney", "Tokyo", "Toronto", "Vienna", "Warsaw", "Zurich",
]


@dataclass(frozen=True)
class State:
    text: str = ""
    query: str = ""
    submitted: bool = False
    open: bool = False


def update(s, msg):
    match msg:
        case ("text", t):
            return replace(s, text=t)
        case ("query", t, _):
            return replace(s, query=t, submitted=True)
        case ("open", v):
            return replace(s, open=v)
    return s


def suggestions(query):
    if not query:
        return []
    lowered = query.lower()
    return [city for city in CITIES if city.lower().startswith(lowered)][:8]


def view(s):
    status = f"Submitted: {s.query}" if s.submitted else "Type a city name."
    return xt.column(
        common.header("AutoSuggestBox", "Typing posts the text; the model filters its data; the next frame's suggestions open the list. Down/Up preview, Enter or the query button submit."),
        common.example("Prefix search over city names.", xt.column(
            xt.suggest("Search cities...", w=320, text=s.text, items=suggestions(s.text), icon="Search", maxlist=200, open=s.open, on_open=lambda v: ("open", v),
                       on_change=lambda t: ("text", t), on_query=lambda t, i: ("query", t, i)),
            xt.text(status, fontsize=13),
            xt.text(f"List open: {'true' if s.open else 'false'}", fontsize=13),
            gap=12,
        )),
        gap=20, items="stretch",
    )
