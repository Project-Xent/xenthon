# cython: language_level=3, boundscheck=False, wraparound=False

import math
import struct
import traceback
from bisect import bisect_left
from enum import IntEnum
from typing import NamedTuple

from cpython.mem cimport PyMem_Free, PyMem_Malloc
from libc.stddef cimport wchar_t
from libc.stdint cimport int32_t, uint32_t, uint64_t
from libc.string cimport memset

from xenthon._xent cimport *


cdef extern from "Python.h":
    wchar_t *PyUnicode_AsWideCharString(object unicode, Py_ssize_t *size) except NULL


K_BOOL = 1
K_I32 = 2
K_F32 = 3
K_F64 = 4
K_ENUM = 5
K_COLOR = 6
K_STRING = 7
K_RESOURCE = 8
K_BYTES = 9
K_SELRANGES = 10
K_GRAD = 11
K_F32S = 12
K_POINTS = 13
K_DATES = 14
K_DENSITIES = 15

P_NONE = XTK_EVENT_PAYLOAD_NONE
P_BOOL = XTK_EVENT_PAYLOAD_BOOL
P_I32 = XTK_EVENT_PAYLOAD_I32
P_F32 = XTK_EVENT_PAYLOAD_F32
P_F64 = XTK_EVENT_PAYLOAD_F64
P_STRING = XTK_EVENT_PAYLOAD_STRING
P_QUERY = XTK_EVENT_PAYLOAD_QUERY
P_RATING = XTK_EVENT_PAYLOAD_RATING
P_INDEX_BOOL = XTK_EVENT_PAYLOAD_INDEX_BOOL
P_RANGE = XTK_EVENT_PAYLOAD_RANGE
P_RANGES = XTK_EVENT_PAYLOAD_RANGES
P_SCROLL = XTK_EVENT_PAYLOAD_SCROLL
P_MOVE = XTK_EVENT_PAYLOAD_MOVE
P_WINDOW = XTK_EVENT_PAYLOAD_WINDOW
P_KEY = XTK_EVENT_PAYLOAD_KEY

include "_ids.pxi"


class KeyMod(IntEnum):
    NONE = XTK_KEY_MOD_NONE
    SHIFT = XTK_KEY_MOD_SHIFT
    CTRL = XTK_KEY_MOD_CTRL
    ALT = XTK_KEY_MOD_ALT
    META = XTK_KEY_MOD_META
    REPEAT = XTK_KEY_MOD_REPEAT


cdef class KeyEvent:
    cdef readonly object code
    cdef readonly uint32_t mods
    cdef public object handled

    def __init__(self, code, uint32_t mods):
        self.code = code
        self.mods = mods
        self.handled = None

    @property
    def key(self):
        return self.code

    @property
    def ctrl(self):
        return (self.mods & XTK_KEY_MOD_CTRL) != 0

    @property
    def shift(self):
        return (self.mods & XTK_KEY_MOD_SHIFT) != 0

    @property
    def alt(self):
        return (self.mods & XTK_KEY_MOD_ALT) != 0

    @property
    def meta(self):
        return (self.mods & XTK_KEY_MOD_META) != 0

    @property
    def repeat(self):
        return (self.mods & XTK_KEY_MOD_REPEAT) != 0


class Theme(IntEnum):
    SYSTEM = FLUX_THEME_SYSTEM
    LIGHT = FLUX_THEME_LIGHT
    DARK = FLUX_THEME_DARK


class Backdrop(IntEnum):
    NONE = FLUX_BACKDROP_NONE
    MICA = FLUX_BACKDROP_MICA
    MICA_ALT = FLUX_BACKDROP_MICA_ALT
    ACRYLIC = FLUX_BACKDROP_ACRYLIC


class ScrollPos:
    __slots__ = ("x", "y", "max_x", "max_y")

    def __init__(self, x, y, max_x, max_y):
        self.x = x
        self.y = y
        self.max_x = max_x
        self.max_y = max_y

    @property
    def at_end(self):
        return self.y >= self.max_y - 1.0


class SelRange(NamedTuple):
    first: int
    last: int

    def has(self, index):
        return self.first <= index <= self.last


def selranges_has(ranges, int index):
    cdef int lo = 0
    cdef int hi = len(ranges)
    cdef int mid
    while lo < hi:
        mid = (lo + hi) // 2
        r = ranges[mid]
        if index < r[0]:
            hi = mid
        elif index > r[1]:
            lo = mid + 1
        else:
            return True
    return False


def selranges_count(ranges):
    cdef int total = 0
    for r in ranges:
        if r[1] >= r[0]:
            total += r[1] - r[0] + 1
    return total


class LinearGrad(NamedTuple):
    x0: float
    y0: float
    x1: float
    y1: float
    c0: int
    c1: int
    s0: float = 0.0
    s1: float = 1.0


cdef XentColor _dl_col(uint32_t rgba) noexcept:
    cdef XentColor c
    c.r = <uint8_t>((rgba >> 24) & 0xffu)
    c.g = <uint8_t>((rgba >> 16) & 0xffu)
    c.b = <uint8_t>((rgba >> 8) & 0xffu)
    c.a = <uint8_t>(rgba & 0xffu)
    return c


cdef XentRect _dl_rect(float x, float y, float w, float h) noexcept:
    cdef XentRect r
    r.x = x
    r.y = y
    r.w = w
    r.h = h
    return r


cdef XentLinearGrad _dl_grad(object grad) except *:
    cdef XentLinearGrad g
    g.x0 = float(grad[0])
    g.y0 = float(grad[1])
    g.x1 = float(grad[2])
    g.y1 = float(grad[3])
    c0 = int(grad[4])
    c1 = int(grad[5])
    g.s0 = float(grad[6]) if len(grad) > 6 else 0.0
    g.s1 = float(grad[7]) if len(grad) > 7 else 1.0
    g.c0 = _dl_col(c0)
    g.c1 = _dl_col(c1)
    return g


cdef class Dl:
    cdef XentDlBuilder *raw

    def __init__(self):
        self.raw = xent_dl_begin()

    def __dealloc__(self):
        if self.raw != NULL:
            xent_dl_abort(self.raw)
            self.raw = NULL

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None and self.raw != NULL:
            xent_dl_abort(self.raw)
            self.raw = NULL

    def fill_rect(self, float x, float y, float w, float h, uint32_t color):
        if self.raw != NULL:
            xent_dl_fillrect(self.raw, _dl_rect(x, y, w, h), _dl_col(color))
        return self

    def stroke_rect(self, float x, float y, float w, float h, uint32_t color, float width=1.0):
        if self.raw != NULL:
            xent_dl_strokerect(self.raw, _dl_rect(x, y, w, h), _dl_col(color), width)
        return self

    def fill_rrect(self, float x, float y, float w, float h, float rx, float ry, uint32_t color):
        if self.raw != NULL:
            xent_dl_fillrrectxy(self.raw, _dl_rect(x, y, w, h), rx, ry, _dl_col(color))
        return self

    def stroke_rrect(self, float x, float y, float w, float h, float rx, float ry, uint32_t color, float width=1.0):
        if self.raw != NULL:
            xent_dl_strokerrectxy(self.raw, _dl_rect(x, y, w, h), rx, ry, _dl_col(color), width)
        return self

    def fill_rect_grad(self, float x, float y, float w, float h, object grad):
        cdef XentLinearGrad g = _dl_grad(grad)
        if self.raw != NULL:
            xent_dl_fillrectgrad(self.raw, _dl_rect(x, y, w, h), &g)
        return self

    def fill_ellipse(self, float x, float y, float w, float h, uint32_t color):
        if self.raw != NULL:
            xent_dl_fillellipse(self.raw, _dl_rect(x, y, w, h), _dl_col(color))
        return self

    def stroke_ellipse(self, float x, float y, float w, float h, uint32_t color, float width=1.0, int cap=0):
        if self.raw != NULL:
            xent_dl_strokeellipse(self.raw, _dl_rect(x, y, w, h), _dl_col(color), width, cap)
        return self

    def stroke_line(self, float x0, float y0, float x1, float y1, uint32_t color, float width=1.0, int cap=0):
        if self.raw != NULL:
            xent_dl_strokeline(self.raw, x0, y0, x1, y1, _dl_col(color), width, cap)
        return self

    def path_begin(self):
        return 0 if self.raw == NULL else xent_dl_pathbegin(self.raw)

    def path_move(self, float x, float y):
        if self.raw != NULL:
            xent_dl_pathmove(self.raw, x, y)
        return self

    def path_line(self, float x, float y):
        if self.raw != NULL:
            xent_dl_pathline(self.raw, x, y)
        return self

    def path_quad(self, float cx, float cy, float x, float y):
        if self.raw != NULL:
            xent_dl_pathquad(self.raw, cx, cy, x, y)
        return self

    def path_cubic(self, float c1x, float c1y, float c2x, float c2y, float x, float y):
        if self.raw != NULL:
            xent_dl_pathcubic(self.raw, c1x, c1y, c2x, c2y, x, y)
        return self

    def path_arc(self, float rx, float ry, float rot_deg, bint large_arc, bint sweep_cw, float x, float y):
        if self.raw != NULL:
            xent_dl_patharc(self.raw, rx, ry, rot_deg, large_arc, sweep_cw, x, y)
        return self

    def path_close(self):
        if self.raw != NULL:
            xent_dl_pathclose(self.raw)
        return self

    def fill_path(self, uint32_t path_idx, int rule, uint32_t color):
        if self.raw != NULL:
            xent_dl_fillpath(self.raw, path_idx, rule, _dl_col(color))
        return self

    def fill_path_grad(self, uint32_t path_idx, int rule, object grad):
        cdef XentLinearGrad g = _dl_grad(grad)
        if self.raw != NULL:
            xent_dl_fillpathgrad(self.raw, path_idx, rule, &g)
        return self

    def stroke_path(self, uint32_t path_idx, uint32_t color, float width=1.0, float miter_limit=10.0,
                    float dash_offset=0.0, int start_cap=0, int end_cap=0, int dash_cap=0, int join=0, object dashes=()):
        cdef XentStrokeStyle st
        cdef Py_ssize_t n = len(dashes)
        cdef float *buf = NULL
        if self.raw == NULL:
            return self
        if n > 0:
            buf = <float *>PyMem_Malloc(n * sizeof(float))
            if buf == NULL:
                raise MemoryError()
            for i in range(n):
                buf[i] = float(dashes[i])
        try:
            st.width = width
            st.miter_limit = miter_limit
            st.dash_offset = dash_offset
            st.start_cap = start_cap
            st.end_cap = end_cap
            st.dash_cap = dash_cap
            st.join = join
            st.dashes = buf
            st.ndash = <uint32_t>n
            xent_dl_strokepath(self.raw, path_idx, &st, _dl_col(color))
        finally:
            if buf != NULL:
                PyMem_Free(buf)
        return self

    def stroke_path_grad(self, uint32_t path_idx, object grad, float width=1.0, float miter_limit=10.0,
                         float dash_offset=0.0, int start_cap=0, int end_cap=0, int dash_cap=0, int join=0, object dashes=()):
        cdef XentStrokeStyle st
        cdef XentLinearGrad g = _dl_grad(grad)
        cdef Py_ssize_t n = len(dashes)
        cdef float *buf = NULL
        if self.raw == NULL:
            return self
        if n > 0:
            buf = <float *>PyMem_Malloc(n * sizeof(float))
            if buf == NULL:
                raise MemoryError()
            for i in range(n):
                buf[i] = float(dashes[i])
        try:
            st.width = width
            st.miter_limit = miter_limit
            st.dash_offset = dash_offset
            st.start_cap = start_cap
            st.end_cap = end_cap
            st.dash_cap = dash_cap
            st.join = join
            st.dashes = buf
            st.ndash = <uint32_t>n
            xent_dl_strokepathgrad(self.raw, path_idx, &st, &g)
        finally:
            if buf != NULL:
                PyMem_Free(buf)
        return self

    def push_clip(self, float x, float y, float w, float h):
        if self.raw != NULL:
            xent_dl_pushcliprect(self.raw, _dl_rect(x, y, w, h))
        return self

    def pop_clip(self):
        if self.raw != NULL:
            xent_dl_popclip(self.raw)
        return self

    def push_opacity(self, float opacity):
        if self.raw != NULL:
            xent_dl_pushopacity(self.raw, opacity)
        return self

    def pop_opacity(self):
        if self.raw != NULL:
            xent_dl_popopacity(self.raw)
        return self

    def finish(self):
        cdef XentDlBuilder *b = self.raw
        cdef XentDl *dl
        cdef size_t need
        cdef bytes out
        if b == NULL:
            return b""
        self.raw = NULL
        dl = xent_dl_end(b)
        if dl == NULL:
            return b""
        try:
            need = xent_dl_encode(dl, NULL, 0)
            if need == 0:
                return b""
            buf = bytearray(need)
            xent_dl_encode(dl, <unsigned char *>buf, need)
            return bytes(buf)
        finally:
            xent_dl_free(dl)


cdef class Spec:
    cdef readonly uint32_t ty
    cdef readonly dict props
    cdef readonly dict events
    cdef readonly bint virtual
    cdef readonly object model
    cdef readonly object primary
    cdef readonly dict shorthands
    cdef readonly tuple preset
    cdef readonly bint a11y

    def __init__(self, ty, props, events, virtual, model, primary, shorthands, preset, a11y):
        self.ty = ty
        self.props = props
        self.events = events
        self.virtual = virtual
        self.model = model
        self.primary = primary
        self.shorthands = shorthands
        self.preset = preset
        self.a11y = a11y


cdef class El:
    cdef public uint32_t ty
    cdef public object key
    cdef public list props
    cdef public dict handlers
    cdef public list kids
    cdef public object items
    cdef public object groups
    cdef public object focus
    cdef public object model
    cdef public object memo


cdef class Items:
    cdef readonly object count
    cdef readonly object item

    def __init__(self, count, item):
        self.count = count
        self.item = item


def items(count, item):
    return Items(count, item)


cdef class A11y:
    cdef readonly dict fields

    def __init__(self, **kw):
        for name in kw:
            if name not in A11Y_FIELDS:
                raise TypeError(f"unknown accessibility field '{name}'")
        self.fields = kw


cdef El blank(uint32_t ty):
    cdef El e = El.__new__(El)
    e.ty = ty
    e.key = None
    e.props = []
    e.handlers = {}
    e.kids = []
    e.items = None
    e.groups = None
    e.focus = None
    e.model = None
    e.memo = None
    return e


cdef object enum_value(object value, object table, str name):
    if not isinstance(value, str):
        return int(value)
    try:
        return table[value]
    except KeyError:
        raise ValueError(f"'{value}' is not a valid value for '{name}'") from None


cdef bytes _pack_selranges(object ranges):
    flat = []
    for r in ranges:
        flat.append(int(r[0]))
        flat.append(int(r[1]))
    return struct.pack(f"<{len(flat)}i", *flat) if flat else b""


cdef bytes _pack_grad(object grad):
    cdef XentLinearGrad g = _dl_grad(grad)
    return struct.pack(
        "<ffffffBBBBBBBB",
        g.x0, g.y0, g.x1, g.y1, g.s0, g.s1,
        g.c0.r, g.c0.g, g.c0.b, g.c0.a,
        g.c1.r, g.c1.g, g.c1.b, g.c1.a,
    )


cdef bytes _pack_f32s(object xs):
    vals = [float(x) for x in xs]
    return struct.pack(f"<{len(vals)}f", *vals) if vals else b""


DENSITY_COLORS = 10


cdef bytes _pack_density(object date, object colors):
    cdef list slots = list(colors)[:DENSITY_COLORS]
    n = len(slots)
    slots += [0] * (DENSITY_COLORS - n)
    return struct.pack("<iI10I", date, n, *slots)


cdef bytes _pack_points(object pts):
    vals = []
    for p in pts:
        vals.append(float(p[0]))
        vals.append(float(p[1]))
    return struct.pack(f"<{len(vals)}f", *vals) if vals else b""


cdef void put_prop(dict props, tuple entry, object value, str name) except *:
    pid, kind, table = entry
    if kind == K_ENUM:
        props[pid] = (pid, kind, enum_value(value, table, name))
    elif kind == K_SELRANGES:
        props[pid] = (pid, K_BYTES, _pack_selranges(value))
    elif kind == K_GRAD:
        props[pid] = (pid, K_BYTES, _pack_grad(value))
    elif kind == K_F32S:
        props[pid] = (pid, K_BYTES, _pack_f32s(value))
    elif kind == K_POINTS:
        props[pid] = (pid, K_BYTES, _pack_points(value))
    elif kind == K_DATES:
        props[pid] = (pid, K_BYTES, struct.pack("<%di" % len(value), *value))
    elif kind == K_DENSITIES:
        props[pid] = (pid, K_BYTES, b"".join([_pack_density(date, colors) for date, colors in value]))
    else:
        props[pid] = (pid, kind, value)


cdef void put_short(dict props, tuple ids, object value) except *:
    values = value if isinstance(value, tuple) else (value,) * len(ids)
    if len(values) != len(ids):
        raise ValueError(f"expected {len(ids)} values, got {len(values)}")
    for pid, v in zip(ids, values):
        props[pid] = (pid, K_F32, v)


cdef void put_a11y(dict props, A11y value) except *:
    for name, v in value.fields.items():
        if v is not None:
            put_prop(props, A11Y_FIELDS[name], v, name)


cdef bint put_model(El e, Spec spec, str name, object value) except -1:
    if name == "items" and spec.model in ("strings", "tabs", "segmented", "selector", "tree"):
        e.model = (spec.model, tuple(value))
        return True
    if name == "names" and spec.model == "names":
        e.model = ("strings", tuple(value))
        return True
    return False


cdef void put_virtual(El e, dict props, object value) except *:
    if callable(value) and not isinstance(value, Items):
        e.items = (0, value)
        return
    cdef Items items_val = <Items>value
    e.items = (items_val.count, items_val.item)
    if e.ty != XTK_CTRL_TREE:
        props[XTK_PROP_ITEM_COUNT] = (XTK_PROP_ITEM_COUNT, K_I32, min(int(items_val.count), 2147483647))


cdef void put_groups(El e, dict props, object value) except *:
    counts, header = value
    counts = tuple(max(int(n), 0) for n in counts)
    e.groups = (counts, header)
    props[XTK_PROP_GROUPS] = (XTK_PROP_GROUPS, K_BYTES, struct.pack("<%di" % len(counts), *counts))


cdef void put_kw(El e, Spec spec, dict props, str name, object value) except *:
    if name == "key":
        e.key = value
    elif name == "focus":
        e.focus = value
    elif (name == "virtual" or (name == "item" and e.ty == XTK_CTRL_TREE)) and spec.virtual:
        put_virtual(e, props, value)
    elif name == "groups" and spec.virtual:
        put_groups(e, props, value)
    elif put_model(e, spec, name, value):
        pass
    elif name in spec.props:
        put_prop(props, spec.props[name], value, name)
    elif name in spec.events:
        event, payload = spec.events[name]
        e.handlers[event] = (payload, value)
    elif name in spec.shorthands:
        put_short(props, spec.shorthands[name], value)
    elif name == "a11y" and spec.a11y:
        put_a11y(props, value)
    else:
        raise TypeError(f"unknown property or event '{name}'")


cdef dict nav_model(El e, dict kw):
    kw = dict(kw)
    nav = (kw.pop("items", None), kw.pop("titlebar", None), kw.pop("title", None))
    if nav != (None, None, None):
        e.model = ("nav", (tuple(nav[0] or ()), int(nav[1] or 0), nav[2]))
    return kw


def el(Spec spec, tuple children, dict kw):
    cdef El e = blank(spec.ty)
    cdef dict props = {}
    for pid, kind, value in spec.preset:
        props[pid] = (pid, kind, value)
    if spec.primary is not None and children and isinstance(children[0], str):
        pid, kind = spec.primary
        props[pid] = (pid, kind, children[0])
        children = children[1:]
    e.kids = [kid for kid in children if kid is not None]
    if spec.model == "nav":
        kw = nav_model(e, kw)
    for name, value in kw.items():
        if value is not None:
            put_kw(e, spec, props, name, value)
    e.props = list(props.values())
    return e


def memo(key, revision, build):
    cdef El e = blank(0)
    e.memo = (key, revision, build)
    return e


def static(key, build):
    return memo(key, None, build)


cdef object lift_handler(object f, int payload, object value):
    if payload == P_NONE or not callable(value):
        return f(value)
    if payload == P_KEY:
        def mapped(ev):
            res = value(ev)
            return None if res is None else f(res)
        return mapped
    return lambda *args: f(value(*args))


def map_msg(f, El e):
    cdef El out = blank(e.ty)
    out.key = e.key
    out.props = e.props
    out.focus = e.focus
    out.model = e.model
    out.handlers = {event: (payload, lift_handler(f, payload, value)) for event, (payload, value) in e.handlers.items()}
    out.kids = [map_msg(f, kid) for kid in e.kids]
    if e.items is not None:
        count, item = e.items
        out.items = (count, lambda i: map_msg(f, item(i)))
    if e.groups is not None:
        counts, header = e.groups
        out.groups = (counts, lambda g: map_msg(f, header(g)))
    if e.memo is not None:
        key, revision, build = e.memo
        out.memo = (key, revision, lambda: map_msg(f, build()))
    return out


cdef XtkNodeRef existing(XtkCtrl ctrl) noexcept:
    cdef XtkNodeRef r
    r.kind = XTK_REF_EXISTING
    r.u.existing = ctrl
    return r


cdef XtkNodeRef local_ref(XtkLocalId local) noexcept:
    cdef XtkNodeRef r
    r.kind = XTK_REF_LOCAL
    r.u.local = local
    return r


cdef XtkNodeRef no_ref() noexcept:
    cdef XtkNodeRef r
    memset(&r, 0, sizeof(r))
    return r


cdef XtkValue c_value(int kind, object v, list keep) except *:
    cdef XtkValue out
    cdef bytes raw
    memset(&out, 0, sizeof(out))
    if kind == K_BOOL:
        out.kind = XTK_VALUE_BOOL
        out.u.b = bool(v)
    elif kind == K_I32:
        out.kind = XTK_VALUE_I32
        out.u.i32 = int(v)
    elif kind == K_F32:
        out.kind = XTK_VALUE_F32
        out.u.f32 = float(v)
    elif kind == K_F64:
        out.kind = XTK_VALUE_F64
        out.u.f64 = float(v)
    elif kind == K_ENUM:
        out.kind = XTK_VALUE_ENUM
        out.u.u32 = int(v)
    elif kind == K_COLOR:
        out.kind = XTK_VALUE_COLOR
        out.u.color.rgba = int(v)
    elif kind == K_RESOURCE:
        out.kind = XTK_VALUE_RESOURCE
        out.u.resource = int(v)
    elif kind == K_BYTES:
        raw = bytes(v)
        keep.append(raw)
        out.kind = XTK_VALUE_BYTES
        out.u.bytes.data = <unsigned char *>raw
        out.u.bytes.len = len(raw)
    else:
        raw = str(v).encode("utf-8")
        keep.append(raw)
        out.kind = XTK_VALUE_STRING
        out.u.string.data = <char *>raw
        out.u.string.len = len(raw)
    return out


cdef object reset_value(int kind, uint32_t pid, uint32_t ty):
    cdef XtkValue v = xtk_prop_default(ty, pid, <XtkValueKind>kind)
    if kind == K_BOOL:
        return bool(v.u.b)
    if kind == K_I32:
        return v.u.i32
    if kind == K_F32:
        return v.u.f32
    if kind == K_ENUM:
        return v.u.u32
    if kind == K_STRING:
        return text(v.u.string.data, v.u.string.len)
    if kind == K_BYTES:
        return b""
    return 0


cdef bint same(object a, object b):
    if isinstance(a, float) and isinstance(b, float) and a != a and b != b:
        return True
    return type(a) is type(b) and a == b


cdef bint wants_focus(object token):
    return token is not None and token is not False


cdef str text(const char *data, uint32_t length):
    if data == NULL or length == 0:
        return ""
    return data[:length].decode("utf-8", "replace")


cdef tuple payload_args(const XtkEventPayload *p):
    cdef int kind = p.kind
    if kind == XTK_EVENT_PAYLOAD_BOOL:
        return (bool(p.u.b),)
    if kind == XTK_EVENT_PAYLOAD_I32:
        return (p.u.i32,)
    if kind == XTK_EVENT_PAYLOAD_F32:
        return (p.u.f32,)
    if kind == XTK_EVENT_PAYLOAD_F64:
        return (p.u.f64,)
    if kind == XTK_EVENT_PAYLOAD_STRING:
        return (text(p.u.string.data, p.u.string.len),)
    if kind == XTK_EVENT_PAYLOAD_QUERY:
        return (text(p.u.query.text, p.u.query.len), p.u.query.index)
    if kind == XTK_EVENT_PAYLOAD_RATING:
        return (p.u.rating.value, p.u.rating.count)
    if kind == XTK_EVENT_PAYLOAD_INDEX_BOOL:
        return (p.u.index_bool.index, bool(p.u.index_bool.value))
    if kind == XTK_EVENT_PAYLOAD_RANGE:
        return (p.u.range.start, p.u.range.end)
    if kind == XTK_EVENT_PAYLOAD_RANGES:
        ranges = []
        if p.u.ranges.data != NULL:
            for i in range(p.u.ranges.count):
                ranges.append(SelRange(p.u.ranges.data[i].first, p.u.ranges.data[i].last))
        return (ranges, p.u.ranges.lead)
    if kind == XTK_EVENT_PAYLOAD_MOVE:
        return (p.u.move.from_, p.u.move.to)
    if kind == XTK_EVENT_PAYLOAD_WINDOW:
        return (p.u.window.first, p.u.window.last)
    if kind == XTK_EVENT_PAYLOAD_SCROLL:
        return (ScrollPos(p.u.scroll.x, p.u.scroll.y, p.u.scroll.max_x, p.u.scroll.max_y),)
    return ()


cdef class Sub:
    cdef uint32_t event
    cdef bint pending
    cdef XtkSubRef token
    cdef XtkSubId id


cdef class Node:
    cdef Runtime rt
    cdef XtkCtrl ctrl
    cdef long local
    cdef uint32_t ty
    cdef object key
    cdef list props
    cdef dict handlers
    cdef list subs
    cdef list kids
    cdef object window
    cdef XtkChangeStamp echo
    cdef uint64_t user_events
    cdef object focus
    cdef object model
    cdef object memo_key
    cdef object memo_rev
    cdef Node owner

    cdef XtkNodeRef target(self):
        return local_ref(<XtkLocalId>self.local) if self.local >= 0 else existing(self.ctrl)


STALE = object()
MEMO = object()


cdef void stale(Node node):
    while node is not None:
        if node.memo_key is not None:
            node.memo_rev = STALE
        node = node.owner


cdef uint32_t trampoline(void *arg, const XtkEvent *ev) noexcept with gil:
    cdef Node node = <Node>arg
    try:
        if ev.id == XTK_EVENT_REALIZE and node.ty != XTK_CTRL_CALENDAR:
            node.window = (ev.payload.u.window.first, ev.payload.u.window.last, ev.payload.u.window.lanes)
            stale(node)
            node.rt.dirty = True
            node.rt.wake()
            return XTK_EVENT_HANDLED
        if ev.change.revision > node.echo.revision:
            node.echo = ev.change
        if ev.cause == XTK_EVENT_CAUSE_USER and ev.id < 64:
            node.user_events |= (<uint64_t>1) << ev.id
        hook = node.handlers.get(ev.id)
        if hook is None:
            return XTK_EVENT_CONTINUE
        payload, handler = hook
        if payload == P_KEY:
            code = ev.payload.u.key.code
            mods = ev.payload.u.key.mods
            try:
                key_enum = KeyCode(code)
            except ValueError:
                key_enum = KeyCode.NONE
            kev = KeyEvent(key_enum, mods)
            msg = handler(kev) if callable(handler) else handler
            if msg is not None:
                node.rt.queue.append(msg)
                node.rt.wake()
            prevent = kev.handled if kev.handled is not None else (msg is not None)
            if prevent:
                return XTK_EVENT_HANDLED | XTK_EVENT_PREVENT_DEFAULT | XTK_EVENT_STOP_PROPAGATION
            return XTK_EVENT_HANDLED if msg is not None else XTK_EVENT_CONTINUE
        msg = handler(*payload_args(&ev.payload)) if payload != P_NONE and callable(handler) else handler
        node.rt.queue.append(msg)
        node.rt.wake()
        return XTK_EVENT_HANDLED
    except BaseException:
        traceback.print_exc()
        return XTK_EVENT_CONTINUE


cdef void frame_cb(void *ctx) noexcept with gil:
    try:
        (<Runtime>ctx).frame()
    except BaseException:
        traceback.print_exc()


cdef const char *cstr(object s, list keep) except? NULL:
    if s is None:
        return NULL
    raw = str(s).encode("utf-8")
    keep.append(raw)
    return <const char *>raw


cdef bint set_strings(XtkTxn *txn, XtkNodeRef target, tuple items) except *:
    cdef list keep = []
    cdef int n = len(items)
    cdef const char **arr = <const char **>PyMem_Malloc(max(n, 1) * sizeof(char *))
    if arr == NULL:
        raise MemoryError()
    try:
        for i, it in enumerate(items):
            arr[i] = cstr(it, keep)
        return xtk_txn_setitems(txn, target, arr, n)
    finally:
        PyMem_Free(arr)


cdef bint set_tabs(XtkTxn *txn, XtkNodeRef target, tuple items) except *:
    cdef list keep = []
    cdef int n = len(items)
    cdef XtkTabDesc *arr = <XtkTabDesc *>PyMem_Malloc(max(n, 1) * sizeof(XtkTabDesc))
    if arr == NULL:
        raise MemoryError()
    try:
        for i, it in enumerate(items):
            it = (None, it) if isinstance(it, str) else it
            arr[i].icon = cstr(it[0], keep)
            arr[i].label = cstr(it[1], keep)
            arr[i].not_closable = len(it) > 2 and not it[2]
        return xtk_txn_settabs(txn, target, arr, n)
    finally:
        PyMem_Free(arr)


cdef bint set_segments(XtkTxn *txn, XtkNodeRef target, tuple items) except *:
    cdef list keep = []
    cdef int n = len(items)
    cdef XtkSegmentedItem *arr = <XtkSegmentedItem *>PyMem_Malloc(max(n, 1) * sizeof(XtkSegmentedItem))
    if arr == NULL:
        raise MemoryError()
    try:
        for i, it in enumerate(items):
            text, icon, tip, disabled = (it, None, None, False) if isinstance(it, str) else it
            arr[i].text = cstr(text, keep)
            arr[i].icon = cstr(icon, keep)
            arr[i].tip = cstr(tip, keep)
            arr[i].disabled = bool(disabled)
        return xtk_txn_setsegitems(txn, target, arr, n)
    finally:
        PyMem_Free(arr)


cdef bint set_selector(XtkTxn *txn, XtkNodeRef target, tuple items) except *:
    cdef list keep = []
    cdef int n = len(items)
    cdef XtkSelectorItem *arr = <XtkSelectorItem *>PyMem_Malloc(max(n, 1) * sizeof(XtkSelectorItem))
    if arr == NULL:
        raise MemoryError()
    try:
        for i, it in enumerate(items):
            it = (None, it) if isinstance(it, str) else it
            arr[i].icon = cstr(it[0], keep)
            arr[i].text = cstr(it[1], keep)
            arr[i].disabled = len(it) > 2 and bool(it[2])
        return xtk_txn_setselitems(txn, target, arr, n)
    finally:
        PyMem_Free(arr)


cdef bint set_nav(XtkTxn *txn, XtkNodeRef target, tuple model) except *:
    cdef list keep = []
    items, titlebar, title = model
    cdef int n = len(items)
    cdef XtkNavDesc desc
    cdef XtkNavItemDesc *arr = <XtkNavItemDesc *>PyMem_Malloc(max(n, 1) * sizeof(XtkNavItemDesc))
    if arr == NULL:
        raise MemoryError()
    memset(arr, 0, max(n, 1) * sizeof(XtkNavItemDesc))
    try:
        for i, it in enumerate(items):
            it = it if isinstance(it, tuple) else (it, None, None)
            arr[i].kind = int(it[0])
            arr[i].icon = cstr(it[1], keep)
            arr[i].label = cstr(it[2], keep)
            if len(it) > 3:
                _, _, _, expanded, unrealized, badge = it
                arr[i].expanded = bool(expanded)
                arr[i].unrealized = bool(unrealized)
                if badge is not None:
                    arr[i].has_badge = True
                    arr[i].badge_mode = int(badge[0])
                    arr[i].badge_value = int(badge[1])
                    arr[i].badge_icon = cstr(badge[2], keep)
        memset(&desc, 0, sizeof(desc))
        desc.items = arr
        desc.nitem = n
        desc.window_title_bar = int(titlebar or 0)
        desc.app_title = cstr(title, keep)
        return xtk_txn_setnav(txn, target, &desc)
    finally:
        PyMem_Free(arr)


cdef XtkTreeNodeDesc *tree_nodes(object nodes, list keep, list owned) except NULL:
    cdef Py_ssize_t n = len(nodes)
    cdef XtkTreeNodeDesc *arr = <XtkTreeNodeDesc *>PyMem_Malloc(max(n, 1) * sizeof(XtkTreeNodeDesc))
    if arr == NULL:
        raise MemoryError()
    memset(arr, 0, max(n, 1) * sizeof(XtkTreeNodeDesc))
    owned.append(<size_t>arr)
    for i, node in enumerate(nodes):
        arr[i].text = cstr(node.text, keep)
        arr[i].icon = cstr(node.icon, keep)
        arr[i].expanded = bool(node.expanded)
        arr[i].disabled = bool(node.disabled)
        arr[i].checked = bool(node.checked)
        arr[i].unrealized = bool(node.unrealized)
        kids = node.children
        arr[i].child_count = len(kids)
        arr[i].children = tree_nodes(kids, keep, owned) if kids else NULL
    return arr


cdef bint set_tree(XtkTxn *txn, XtkNodeRef target, tuple roots) except *:
    cdef list keep = []
    cdef list owned = []
    cdef XtkTreeDesc desc
    memset(&desc, 0, sizeof(desc))
    try:
        desc.roots = tree_nodes(roots, keep, owned)
        desc.nroot = len(roots)
        return xtk_txn_settree(txn, target, &desc)
    finally:
        for address in owned:
            PyMem_Free(<void *><size_t>address)


cdef void set_model(XtkTxn *txn, XtkNodeRef target, object model) except *:
    kind, value = model
    if kind == "strings":
        ok = set_strings(txn, target, value)
    elif kind == "tabs":
        ok = set_tabs(txn, target, value)
    elif kind == "segmented":
        ok = set_segments(txn, target, value)
    elif kind == "selector":
        ok = set_selector(txn, target, value)
    elif kind == "tree":
        ok = set_tree(txn, target, value)
    else:
        ok = set_nav(txn, target, value)
    if not ok:
        raise ValueError(f"invalid {kind} items: {value!r}")


cdef object empty_model(object model):
    kind = model[0]
    return (kind, ((), False, None) if kind == "nav" else ())


cdef bint has_sub(Node node, uint32_t event):
    cdef Sub sub
    for sub in node.subs:
        if sub.event == event:
            return True
    return False


cdef tuple prop_of(list props, uint32_t pid):
    cdef tuple p
    for p in props:
        if p[0] == pid:
            return p
    return None


def group_row(counts, row):
    item = 0
    for g, size in enumerate(counts):
        if row == 0:
            return g, -1
        if row <= size:
            return g, item + row - 1
        row -= 1 + size
        item += size
    return -1, row + item


cdef int tree_flat_count(object nodes):
    cdef int total = 0
    for node in nodes:
        total += 1
        if node.expanded and node.children:
            total += tree_flat_count(node.children)
    return total


cdef class Recon:
    cdef Runtime rt
    cdef XtkTxn *txn
    cdef list graveyard
    cdef Node focus
    cdef Node owner
    cdef object memo_pending

    cdef void claim(self, Node node):
        node.owner = self.owner
        if self.memo_pending is not None:
            node.memo_key, node.memo_rev = self.memo_pending
            self.memo_pending = None

    cdef El realize(self, El e, object window):
        if e.items is None:
            return e
        cdef El out = blank(e.ty)
        cdef uint32_t row_ty = XTK_CTRL_TREEITEM if e.ty == XTK_CTRL_TREE else XTK_CTRL_LISTITEM
        is_tree = e.ty == XTK_CTRL_TREE
        count, item = e.items
        groups = None if is_tree else e.groups
        if is_tree:
            total = tree_flat_count(e.model[1]) if (e.model is not None and e.model[0] == "tree") else 0
            count = total
        else:
            total = count
            if groups is not None:
                total = sum(groups[0])
                count = total + len(groups[0])
        if count <= 0:
            out.key = e.key
            out.handlers = e.handlers
            out.items = e.items
            out.groups = groups
            out.focus = e.focus
            out.model = e.model
            out.props = [p for p in e.props if p[0] != XTK_PROP_REALIZED_FIRST]
            out.props.append((XTK_PROP_REALIZED_FIRST, K_I32, 0))
            out.kids = list(e.kids)
            return out
        height = 600.0
        item_h = 40.0
        for pid, kind, value in e.props:
            if pid == XTK_PROP_HEIGHT and value > 0:
                height = value
            elif pid == XTK_PROP_ITEM_HEIGHT and value > 0:
                item_h = value
        first, last, lanes = window if window is not None else (0, math.ceil(height / item_h) + 3, 1)
        if last >= count:
            span = last - first
            last = count - 1
            first = max(last - span, 0)
            if groups is None:
                first -= first % max(lanes, 1)
        first = max(first, 0)
        out.key = e.key
        out.handlers = e.handlers
        out.items = e.items
        out.groups = groups
        out.focus = e.focus
        out.model = e.model
        out.props = [p for p in e.props if p[0] != XTK_PROP_REALIZED_FIRST and (groups is None or p[0] != XTK_PROP_ITEM_COUNT)]
        if groups is not None:
            out.props.append((XTK_PROP_ITEM_COUNT, K_I32, min(int(total), 2147483647)))
        out.props.append((XTK_PROP_REALIZED_FIRST, K_I32, first))
        out.kids = list(e.kids)
        span = max(last - first + 1, 1)
        if groups is None:
            for i in range(first, last + 1):
                out.kids.append(self.item_row(item, row_ty, i, i, span))
            return out
        counts, header = groups
        group, at = group_row(counts, first)
        if at >= 0:
            out.kids.append(self.header_row(header, group))
        for i in range(first, last + 1):
            group, at = group_row(counts, i)
            out.kids.append(self.header_row(header, group) if at < 0 else self.item_row(item, row_ty, i, at, span))
        return out

    cdef El item_row(self, object item, uint32_t row_ty, int row_index, int item_index, int span):
        cdef El row = blank(row_ty)
        row.key = row_index % span
        row.kids = [item(item_index)]
        return row

    cdef El header_row(self, object header, int group):
        cdef El head = blank(XTK_CTRL_GROUPHEADER)
        head.key = ("group", group)
        head.kids = [header(group)]
        return head

    cdef void subscribe(self, Node node, uint32_t event) except *:
        cdef uint32_t phases = XTK_EVENT_PHASE_MASK_TARGET
        if event == XTK_EVENT_KEY_DOWN or event == XTK_EVENT_KEY_UP:
            phases = XTK_EVENT_PHASE_MASK_TARGET | XTK_EVENT_PHASE_MASK_BUBBLE
        cdef XtkSubRef token = xtk_txn_on(self.txn, node.target(), event, phases, trampoline, <void *>node)
        if token == 0xFFFFFFFFu:
            raise RuntimeError(f"subscribe event {event} failed")
        cdef Sub sub = Sub.__new__(Sub)
        sub.event = event
        sub.pending = True
        sub.token = token
        sub.id = 0
        node.subs.append(sub)

    cdef void subscribe_all(self, Node node, El e) except *:
        for event in e.handlers:
            if not has_sub(node, event):
                self.subscribe(node, event)
        if e.items is not None and not has_sub(node, XTK_EVENT_REALIZE):
            self.subscribe(node, XTK_EVENT_REALIZE)

    cdef Node create(self, El e, XtkNodeRef parent, XtkNodeRef before):
        e = self.realize(e, None)
        cdef list keep = []
        cdef Py_ssize_t n = len(e.props)
        cdef XtkPropPatch *patches = <XtkPropPatch *>PyMem_Malloc(max(n, 1) * sizeof(XtkPropPatch))
        cdef XtkLocalId local
        if patches == NULL:
            raise MemoryError()
        try:
            for i, (pid, kind, value) in enumerate(e.props):
                patches[i].id = pid
                patches[i].value = c_value(kind, value, keep)
                patches[i].change.source = 0
                patches[i].change.revision = 0
            local = xtk_txn_create(self.txn, e.ty, parent, before, patches, <uint32_t>n)
        finally:
            PyMem_Free(patches)
        if local == 0xFFFFFFFFu:
            raise RuntimeError(f"create control type {e.ty} failed")
        cdef Node node = Node.__new__(Node)
        node.rt = self.rt
        node.ctrl = 0
        node.local = local
        node.ty = e.ty
        node.key = e.key
        node.props = e.props
        node.handlers = e.handlers
        node.subs = []
        node.kids = []
        node.window = None
        node.user_events = 0
        node.focus = e.focus
        if wants_focus(e.focus):
            self.focus = node
        node.model = e.model
        if e.model is not None:
            set_model(self.txn, local_ref(local), e.model)
        self.subscribe_all(node, e)
        node.memo_key = None
        node.memo_rev = None
        self.claim(node)
        saved = self.owner
        if node.memo_key is not None:
            self.owner = node
        for kid in e.kids:
            node.kids.append(self.place([], None, <El>kid, local_ref(local), no_ref(), []))
        self.owner = saved
        return node

    cdef object forced(self, Node node):
        cdef XtkPropertyId out[XTK_MIRROR_MAX]
        cdef uint32_t n
        if node.user_events == 0:
            return ()
        ids = set()
        for event in range(1, 64):
            if node.user_events & ((<uint64_t>1) << event):
                n = xtk_catalog_mirrors(node.ty, event, out)
                for i in range(n):
                    ids.add(out[i])
        node.user_events = 0
        return ids

    cdef void set_prop(self, XtkCtrl ctrl, uint32_t pid, int kind, object value, XtkChangeStamp stamp) except *:
        cdef list keep = []
        if not xtk_txn_set(self.txn, existing(ctrl), pid, c_value(kind, value, keep), stamp):
            raise RuntimeError(f"set property {pid} failed")

    cdef void diff_props(self, Node node, El e) except *:
        cdef XtkChangeStamp zero
        zero.source = 0
        zero.revision = 0
        forced = self.forced(node)
        cdef list old = node.props
        cdef tuple prev
        for pid, kind, value in e.props:
            prev = prop_of(old, pid)
            if prev is not None and same(prev[2], value) and pid not in forced:
                continue
            self.set_prop(node.ctrl, pid, kind, value, node.echo)
        for pid, kind, value in old:
            if prop_of(e.props, pid) is None:
                self.set_prop(node.ctrl, pid, kind, reset_value(kind, pid, node.ty), zero)

    cdef void diff_subs(self, Node node, El e) except *:
        cdef Sub sub
        kept = []
        for sub in node.subs:
            wanted = sub.event in e.handlers or (sub.event == XTK_EVENT_REALIZE and e.items is not None)
            if wanted:
                kept.append(sub)
            elif not sub.pending:
                xtk_txn_off(self.txn, sub.id)
        node.subs = kept
        self.subscribe_all(node, e)

    cdef void update(self, Node node, El e) except *:
        self.claim(node)
        e = self.realize(e, node.window)
        self.diff_props(node, e)
        if not same(node.model, e.model):
            set_model(self.txn, existing(node.ctrl), e.model if e.model is not None else empty_model(node.model))
        node.model = e.model
        node.handlers = e.handlers
        self.diff_subs(node, e)
        node.props = e.props
        node.key = e.key
        if wants_focus(e.focus) and not same(node.focus, e.focus):
            self.focus = node
        node.focus = e.focus
        saved = self.owner
        if node.memo_key is not None:
            self.owner = node
        node.kids = self.reconcile_kids(node.kids, e.kids, existing(node.ctrl))
        self.owner = saved

    cdef list match(self, list old, list new):
        cdef Node n
        cdef El e
        keyed = {}
        unkeyed = []
        for j, n in enumerate(old):
            if n.memo_key is not None:
                keyed[(MEMO, n.memo_key)] = j
            elif n.key is not None:
                keyed[(n.key, n.ty)] = j
            else:
                unkeyed.append(j)
        cursor = 0
        out = []
        for e in new:
            if e.memo is not None:
                out.append(keyed.pop((MEMO, e.memo[0]), None))
            elif e.key is not None:
                out.append(keyed.pop((e.key, e.ty), None))
            else:
                hit = cursor < len(unkeyed) and (<Node>old[unkeyed[cursor]]).ty == e.ty
                out.append(unkeyed[cursor] if hit else None)
                cursor += 1
        return out

    cdef Node adopt(self, Node prev, object oi, El e, XtkNodeRef parent, XtkNodeRef before, list taken):
        if prev is not None and prev.ty == e.ty:
            taken[oi] = True
            self.update(prev, e)
            return prev
        return self.create(e, parent, before)

    cdef Node place(self, list old, object oi, El e, XtkNodeRef parent, XtkNodeRef before, list taken):
        cdef Node prev = <Node>old[oi] if oi is not None else None
        if e.memo is None:
            return self.adopt(prev, oi, e, parent, before, taken)
        key, revision, build = e.memo
        if prev is not None and same(prev.memo_rev, revision):
            taken[oi] = True
            prev.owner = self.owner
            return prev
        built = build()
        while (<El>built).memo is not None:
            built = (<El>built).memo[2]()
        self.memo_pending = (key, revision)
        return self.adopt(prev, oi, built, parent, before, taken)

    cdef list reconcile_kids(self, list old, list new, XtkNodeRef parent):
        assign = self.match(old, new)
        stay = stays(assign)
        taken = [False] * len(old)
        out = [None] * len(new)
        cdef XtkNodeRef next_ref = no_ref()
        cdef Node node
        for i in range(len(new) - 1, -1, -1):
            oi = assign[i]
            node = self.place(old, oi, <El>new[i], parent, next_ref, taken)
            if oi is not None and taken[oi] and not stay[i]:
                xtk_txn_move(self.txn, parent, node.target(), next_ref)
            next_ref = node.target()
            out[i] = node
        for j, n in enumerate(old):
            if not taken[j]:
                xtk_txn_drop(self.txn, existing((<Node>n).ctrl))
                self.graveyard.append(n)
        return out


cdef list stays(list assign):
    tails = []
    tail_vals = []
    prev = [-1] * len(assign)
    for i, oi in enumerate(assign):
        if oi is None:
            continue
        pos = bisect_left(tail_vals, oi)
        prev[i] = tails[pos - 1] if pos > 0 else -1
        if pos == len(tails):
            tails.append(i)
            tail_vals.append(oi)
        else:
            tails[pos] = i
            tail_vals[pos] = oi
    keep = [False] * len(assign)
    cur = tails[len(tails) - 1] if tails else -1
    while cur >= 0:
        keep[cur] = True
        cur = prev[cur]
    return keep


cdef void resolve(Node node, XtkBatchResult *result):
    if node.local >= 0:
        node.ctrl = result.controls[node.local].control
        node.local = -1
    cdef Sub sub
    for sub in node.subs:
        if sub.pending:
            sub.id = result.subscriptions[sub.token].id
            sub.pending = False
    for kid in node.kids:
        resolve(<Node>kid, result)


cdef class Runtime:
    cdef object model
    cdef object update_fn
    cdef object view_fn
    cdef public list queue
    cdef public list calls
    cdef public bint dirty
    cdef public dict regions
    cdef FluxApp *flux
    cdef XtkScene scene
    cdef XtkCtrl root
    cdef object tree

    cdef void wake(self) noexcept:
        if self.flux != NULL:
            flux_app_redraw(self.flux)

    cdef void frame(self) except *:
        drained = False
        while self.queue:
            batch, self.queue = self.queue, []
            for msg in batch:
                result = self.update_fn(self.model, msg)
                if result is not None:
                    self.model = result
            drained = True
        if not drained and not self.dirty and self.tree is not None:
            return
        self.dirty = False
        top = self.view_fn(self.model)
        cdef XtkTxn txn
        cdef XtkBatchDiag diag
        cdef XtkBatchResult *result_ptr
        memset(&txn, 0, sizeof(txn))
        memset(&diag, 0, sizeof(diag))
        if not xtk_txn_begin(&self.scene, &txn):
            raise RuntimeError("begin transaction failed")
        cdef Recon recon = Recon.__new__(Recon)
        recon.rt = self
        recon.txn = &txn
        recon.graveyard = []
        recon.focus = None
        recon.owner = None
        recon.memo_pending = None
        try:
            old = [self.tree] if self.tree is not None else []
            nodes = recon.reconcile_kids(old, [top], existing(self.root))
        except BaseException:
            xtk_txn_abort(&txn)
            self.dirty = True
            raise
        result_ptr = xtk_txn_commit(&txn, &diag)
        if result_ptr == NULL:
            raise RuntimeError(f"commit failed: stage {diag.stage} error {diag.error} op {diag.failed_op}")
        resolve(<Node>nodes[0], result_ptr)
        xtk_batchresult_destroy(result_ptr)
        self.tree = nodes[0]
        if recon.focus is not None:
            flux_app_setfocus(self.flux, recon.focus.ctrl)


cdef Runtime running = None
cdef bint hot_reloading = False


def _set_hot_reloading(flag):
    global hot_reloading
    hot_reloading = bool(flag)


cdef void wake_cb(void *ctx) noexcept nogil:
    flux_app_redraw(<FluxApp *>ctx)


class PixelFormat(IntEnum):
    BGRA8 = FLUX_PIXEL_BGRA8
    RGBA8 = FLUX_PIXEL_RGBA8
    BGRA8_PREMUL = FLUX_PIXEL_BGRA8_PREMUL
    RGBA8_PREMUL = FLUX_PIXEL_RGBA8_PREMUL


def image_source(str path):
    return flux_image_respath(path.encode("utf-8"))


def _check_pixels(const uint8_t[::1] view, uint32_t width, uint32_t height, uint32_t stride):
    if width == 0 or height == 0:
        raise ValueError("width and height must be positive")
    cdef size_t row = <size_t>width * 4
    cdef size_t s = row if stride == 0 else <size_t>stride
    if s < row:
        raise ValueError("stride smaller than width * 4")
    cdef size_t need = (<size_t>(height - 1)) * s + row
    if <size_t>view.shape[0] < need:
        raise ValueError("pixel buffer shorter than required stride * height")


def image_pixels(pixels, uint32_t width, uint32_t height, uint32_t stride=0, int format=FLUX_PIXEL_BGRA8):
    cdef const uint8_t[::1] view = pixels
    _check_pixels(view, width, height, stride)
    return flux_image_respixels(&view[0], width, height, stride, <FluxPixelFormat>format)


def image_pixels_update(uint64_t res, pixels, uint32_t width, uint32_t height, uint32_t stride=0, int format=FLUX_PIXEL_BGRA8):
    cdef const uint8_t[::1] view = pixels
    _check_pixels(view, width, height, stride)
    return bool(flux_image_resupdate(res, &view[0], width, height, stride, <FluxPixelFormat>format))


def image_pixels_free(uint64_t res):
    flux_image_resfree(res)


def animations_enabled():
    return flux_animations_enabled()


def set_animations(int mode):
    flux_anim_override(mode)


cdef El put_extra(El e, uint32_t pid, int kind, object value):
    e.props = [p for p in e.props if p[0] != pid]
    e.props.append((pid, kind, value))
    return e


def styled(El e, *, bg=None, border=None, radius=None, border_w=None, opacity=None, tx=None, ty=None, sx=None, sy=None, rot=None):
    for pid, kind, value in (
        (XTK_PROP_STYLE_BG, K_COLOR, bg), (XTK_PROP_STYLE_BORDER, K_COLOR, border),
        (XTK_PROP_STYLE_RADIUS, K_F32, radius), (XTK_PROP_STYLE_BORDER_W, K_F32, border_w),
        (XTK_PROP_STYLE_OPACITY, K_F32, opacity), (XTK_PROP_STYLE_TX, K_F32, tx),
        (XTK_PROP_STYLE_TY, K_F32, ty), (XTK_PROP_STYLE_SX, K_F32, sx),
        (XTK_PROP_STYLE_SY, K_F32, sy), (XTK_PROP_STYLE_ROTATION, K_F32, rot),
    ):
        if value is not None:
            put_extra(e, pid, kind, value)
    return e


def motion(El e, *, implicit_mask=0, opacity_dur=0.0, transform_dur=0.0, brush_dur=0.0, enter_exit=None):
    put_extra(e, XTK_PROP_MOTION_IMPLICIT, K_BYTES,
              struct.pack("<Ifff", int(implicit_mask), opacity_dur, transform_dur, brush_dur))
    if enter_exit is not None:
        put_extra(e, XTK_PROP_MOTION_ENTER_EXIT, K_ENUM, int(enter_exit))
    return e


def connected(El e, str key, kind):
    put_extra(e, XTK_PROP_CONNECTED_CONFIG, K_BYTES, struct.pack("<IIfff", int(kind), 1, 0.0, 0.0, 0.0))
    return put_extra(e, XTK_PROP_CONNECTED_KEY, K_STRING, key)


def connected_coord(El e, str key):
    return put_extra(e, XTK_PROP_CONNECTED_COORD, K_STRING, key)


def set_backdrop(backdrop):
    cdef Runtime rt = running
    if rt is None or rt.flux == NULL:
        return False
    flux_window_setbackdrop(flux_app_window(rt.flux), int(backdrop))
    return True


def nav_transition(int prev, int next, mode):
    return xtk_nav_transition(prev, next, int(mode))


def region(key, build):
    cdef Runtime rt = running
    return memo(key, ("region", rt.regions.get(key, 0) if rt is not None else 0), build)


def invalidate(key):
    cdef Runtime rt = running
    if rt is None or rt.flux == NULL:
        return False
    rt.regions[key] = rt.regions.get(key, 0) + 1
    rt.dirty = True
    flux_app_invoke(rt.flux, wake_cb, <void *>rt.flux)
    return True


def post(msg):
    """Queue ``msg`` for ``update`` and wake the window thread. Safe to call from any thread.

    Returns False when no app is running; the message is dropped then.
    """
    cdef Runtime rt = running
    if rt is None or rt.flux == NULL:
        return False
    rt.queue.append(msg)
    flux_app_invoke(rt.flux, wake_cb, <void *>rt.flux)
    return True


cdef void call_cb(void *ctx) noexcept with gil:
    cdef Runtime rt = running
    if rt is None:
        return
    calls, rt.calls = rt.calls, []
    for fn in calls:
        try:
            fn()
        except BaseException:
            traceback.print_exc()


def invoke(fn):
    """Run ``fn`` on the window thread. Safe to call from any thread.

    Returns False when no app is running; ``fn`` is dropped then.
    """
    cdef Runtime rt = running
    if rt is None or rt.flux == NULL:
        return False
    rt.calls.append(fn)
    flux_app_invoke(rt.flux, call_cb, NULL)
    return True


def hot_swap(update, view):
    """Window thread. Render with the new functions now; keep the old ones when that raises."""
    cdef Runtime rt = running
    if rt is None:
        return False
    old = (rt.update_fn, rt.view_fn)
    pending, rt.queue = rt.queue, []
    rt.update_fn, rt.view_fn = update, view
    rt.dirty = True
    ok = True
    try:
        rt.frame()
    except BaseException:
        traceback.print_exc()
        rt.update_fn, rt.view_fn = old
        rt.dirty = True
        ok = False
    rt.queue = pending + rt.queue
    rt.wake()
    return ok


def run(model, update, view, *, title="xenthon", width=960, height=640, theme=Theme.SYSTEM, backdrop=Backdrop.MICA, hot=False):
    """With ``hot``, the module defining ``update`` and the ``.py`` files beside it are watched and reloaded."""
    if hot_reloading:
        return 0
    cdef Runtime rt = Runtime.__new__(Runtime)
    cdef FluxAppCfg cfg
    cdef XtkHost *host
    cdef int code
    cdef wchar_t *wide = PyUnicode_AsWideCharString(str(title), NULL)
    memset(&cfg, 0, sizeof(cfg))
    cfg.title = wide
    cfg.width = width
    cfg.height = height
    cfg.theme = int(theme)
    cfg.backdrop = int(backdrop)
    flux_controls_all()
    rt.flux = flux_app_create(&cfg)
    PyMem_Free(wide)
    if rt.flux == NULL:
        return 1
    host = flux_app_attachhost(rt.flux)
    if host == NULL:
        flux_app_destroy(rt.flux)
        return 1
    rt.model = model
    rt.update_fn = update
    rt.view_fn = view
    rt.queue = []
    rt.calls = []
    rt.regions = {}
    rt.dirty = True
    rt.tree = None
    rt.scene = xtk_scene_fromhost(host)
    rt.root = xtk_scene_root(&rt.scene)
    flux_app_onframe(rt.flux, frame_cb, <void *>rt)
    flux_app_redraw(rt.flux)
    session = None
    if hot:
        from xenthon._hot import Session
        session = Session(update, view)
    global running
    running = rt
    if session is not None:
        session.start()
    try:
        with nogil:
            code = flux_app_run(rt.flux)
    finally:
        running = None
        if session is not None:
            session.stop()
    flux_app_onframe(rt.flux, NULL, NULL)
    flux_host_destroy(host)
    flux_app_destroy(rt.flux)
    rt.flux = NULL
    rt.tree = None
    return code


include "_controls.pxi"
