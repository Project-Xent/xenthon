from dataclasses import dataclass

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


def update(s, msg):
    match msg:
        case ("text", t):
            return State(t, s.query, s.submitted)
        case ("query", t, _):
            return State(s.text, t, True)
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
            xt.suggest("Search cities...", w=320, text=s.text, items=suggestions(s.text), icon="Search",
                       on_change=lambda t: ("text", t), on_query=lambda t, i: ("query", t, i)),
            xt.text(status, fontsize=13),
            gap=12,
        )),
        gap=20, items="stretch",
    )
