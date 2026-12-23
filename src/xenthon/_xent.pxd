from libc.stddef cimport wchar_t
from libc.stdint cimport uint8_t, uint32_t, int32_t, uint64_t


cdef extern from "xtk/xtk_scene.h" nogil:
    ctypedef uint64_t XtkCtrl
    ctypedef uint64_t XtkResource
    ctypedef uint32_t XtkCtrlId
    ctypedef uint32_t XtkPropertyId
    ctypedef uint32_t XtkEventId
    ctypedef uint32_t XtkLocalId
    ctypedef uint32_t XtkSubRef
    ctypedef uint64_t XtkSubId
    ctypedef uint64_t XtkSourceId

    ctypedef struct XtkColor:
        uint32_t rgba

    ctypedef struct XtkChangeStamp:
        XtkSourceId source
        uint64_t revision

    ctypedef union XtkNodeRefU:
        XtkCtrl existing
        XtkLocalId local

    ctypedef struct XtkNodeRef:
        int kind
        XtkNodeRefU u

    ctypedef struct XtkValueString:
        char *data
        uint32_t len

    ctypedef struct XtkValueBytes:
        unsigned char *data
        uint32_t len

    ctypedef union XtkValueU:
        bint b
        int32_t i32
        float f32
        double f64
        uint32_t u32
        XtkColor color
        XtkValueString string
        XtkResource resource
        XtkValueBytes bytes

    ctypedef struct XtkValue:
        int kind
        XtkValueU u

    ctypedef struct XtkPropPatch:
        XtkPropertyId id
        XtkValue value
        XtkChangeStamp change

    ctypedef struct XtkPayloadString:
        const char *data
        uint32_t len

    ctypedef struct XtkPayloadQuery:
        const char *text
        uint32_t len
        int32_t index

    ctypedef struct XtkPayloadRating:
        double value
        int32_t count

    ctypedef struct XtkPayloadIndexBool:
        int32_t index
        bint value

    ctypedef struct XtkPayloadRange:
        float start
        float end

    ctypedef struct XtkSelRange:
        int32_t first
        int32_t last

    ctypedef struct XtkPayloadRanges:
        const XtkSelRange *data
        uint32_t count
        int32_t lead

    ctypedef struct XtkPayloadWindow:
        int32_t first
        int32_t last
        int32_t lanes

    ctypedef struct XtkPayloadScroll:
        float x
        float y
        float max_x
        float max_y

    ctypedef struct XtkPayloadMove:
        int32_t from_ "from"
        int32_t to

    ctypedef struct XtkPayloadKey:
        uint32_t code
        uint32_t mods

    ctypedef union XtkEventPayloadU:
        bint b
        int32_t i32
        float f32
        double f64
        XtkPayloadString string
        XtkPayloadQuery query
        XtkPayloadRating rating
        XtkPayloadIndexBool index_bool
        XtkPayloadRange range
        XtkPayloadRanges ranges
        XtkPayloadWindow window
        XtkPayloadScroll scroll
        XtkPayloadMove move
        XtkPayloadKey key

    ctypedef struct XtkEventPayload:
        int kind
        XtkEventPayloadU u

    ctypedef struct XtkEvent:
        XtkEventId id
        XtkCtrl source
        XtkCtrl target
        XtkCtrl current_target
        int phase
        int cause
        uint64_t scene_revision
        XtkChangeStamp change
        XtkEventPayload payload

    ctypedef uint32_t (*XtkEventFn)(void *arg, const XtkEvent *event) noexcept

    ctypedef struct XtkHost:
        pass

    ctypedef struct XtkBatch:
        pass

    ctypedef struct XtkScene:
        XtkHost *host

    ctypedef struct XtkTxn:
        XtkScene *scene
        XtkBatch *batch
        bint borrowed

    ctypedef struct XtkControlMapping:
        XtkLocalId local
        XtkCtrl control

    ctypedef struct XtkSubMapping:
        XtkSubRef token
        XtkSubId id

    ctypedef struct XtkBatchResult:
        XtkControlMapping *controls
        uint32_t control_count
        XtkSubMapping *subscriptions
        uint32_t subscription_count

    ctypedef struct XtkBatchDiag:
        int error
        uint32_t failed_op
        int stage

    enum:
        XTK_REF_NONE
        XTK_REF_EXISTING
        XTK_REF_LOCAL
        XTK_VALUE_BOOL
        XTK_VALUE_I32
        XTK_VALUE_F32
        XTK_VALUE_F64
        XTK_VALUE_ENUM
        XTK_VALUE_COLOR
        XTK_VALUE_STRING
        XTK_VALUE_RESOURCE
        XTK_VALUE_BYTES
        XTK_EVENT_PHASE_MASK_TARGET
        XTK_EVENT_PHASE_MASK_BUBBLE
        XTK_EVENT_CONTINUE
        XTK_EVENT_HANDLED
        XTK_EVENT_PREVENT_DEFAULT
        XTK_EVENT_STOP_PROPAGATION
        XTK_EVENT_CAUSE_USER
        XTK_EVENT_PAYLOAD_NONE
        XTK_EVENT_PAYLOAD_BOOL
        XTK_EVENT_PAYLOAD_I32
        XTK_EVENT_PAYLOAD_F32
        XTK_EVENT_PAYLOAD_F64
        XTK_EVENT_PAYLOAD_STRING
        XTK_EVENT_PAYLOAD_QUERY
        XTK_EVENT_PAYLOAD_RATING
        XTK_EVENT_PAYLOAD_INDEX_BOOL
        XTK_EVENT_PAYLOAD_RANGE
        XTK_EVENT_PAYLOAD_RANGES
        XTK_EVENT_PAYLOAD_WINDOW
        XTK_EVENT_PAYLOAD_SCROLL
        XTK_EVENT_PAYLOAD_MOVE
        XTK_EVENT_PAYLOAD_KEY
        XTK_MIRROR_MAX

    XtkScene xtk_scene_fromhost(XtkHost *host)
    XtkCtrl xtk_scene_root(const XtkScene *scene)
    bint xtk_txn_begin(XtkScene *scene, XtkTxn *out)
    XtkBatchResult *xtk_txn_commit(XtkTxn *txn, XtkBatchDiag *diagnostic)
    void xtk_txn_abort(XtkTxn *txn)
    XtkLocalId xtk_txn_create(XtkTxn *txn, XtkCtrlId type, XtkNodeRef parent, XtkNodeRef before,
                              const XtkPropPatch *props, uint32_t prop_count)
    bint xtk_txn_drop(XtkTxn *txn, XtkNodeRef target)
    bint xtk_txn_set(XtkTxn *txn, XtkNodeRef target, XtkPropertyId id, XtkValue value, XtkChangeStamp change)
    bint xtk_txn_move(XtkTxn *txn, XtkNodeRef parent, XtkNodeRef child, XtkNodeRef before)
    XtkSubRef xtk_txn_on(XtkTxn *txn, XtkNodeRef target, XtkEventId event, uint32_t phases, XtkEventFn fn, void *arg)
    bint xtk_txn_off(XtkTxn *txn, XtkSubId id)
    void xtk_batchresult_destroy(XtkBatchResult *result)

    ctypedef struct XtkTabDesc:
        const char *icon
        const char *label
        bint not_closable

    ctypedef struct XtkSegmentedItem:
        const char *text
        const char *icon
        const char *tip
        bint disabled

    ctypedef struct XtkSelectorItem:
        const char *text
        const char *icon
        bint disabled

    ctypedef struct XtkNavItemDesc:
        int kind
        const char *icon
        const char *label
        bint unrealized
        bint expanded
        bint has_badge
        uint32_t badge_mode
        int badge_value
        const char *badge_icon

    ctypedef struct XtkNavDesc:
        const XtkNavItemDesc *items
        int nitem
        int sel
        uint8_t window_title_bar
        const char *app_title

    ctypedef struct XtkTreeNodeDesc:
        const char *text
        const char *icon
        bint expanded
        bint disabled
        bint checked
        bint unrealized
        const XtkTreeNodeDesc *children
        int32_t child_count

    ctypedef struct XtkTreeDesc:
        const XtkTreeNodeDesc *roots
        int32_t nroot

    bint xtk_txn_settree(XtkTxn *txn, XtkNodeRef target, const XtkTreeDesc *tree)
    bint xtk_txn_setitems(XtkTxn *txn, XtkNodeRef target, const char *const *items, int count)
    bint xtk_txn_setselitems(XtkTxn *txn, XtkNodeRef target, const XtkSelectorItem *items, int count)
    bint xtk_txn_setsegitems(XtkTxn *txn, XtkNodeRef target, const XtkSegmentedItem *items, int count)
    bint xtk_txn_settabs(XtkTxn *txn, XtkNodeRef target, const XtkTabDesc *tabs, int count)
    bint xtk_txn_setnav(XtkTxn *txn, XtkNodeRef target, const XtkNavDesc *nav)


cdef extern from "xtk/xtk_catalog.h" nogil:
    ctypedef enum XtkValueKind:
        pass

    XtkValue xtk_prop_default(XtkCtrlId type, XtkPropertyId id, XtkValueKind kind)
    uint32_t xtk_catalog_mirrors(XtkCtrlId control, XtkEventId event, XtkPropertyId *out)
    bint xtk_catalog_tabstop(XtkCtrlId control)


cdef extern from "fluxent/flux_app.h" nogil:
    ctypedef struct FluxApp:
        pass

    ctypedef struct FluxAppCfg:
        const wchar_t *title
        int width
        int height
        int theme
        int backdrop
        void *on_start
        void *on_stop
        void *user

    enum:
        FLUX_BACKDROP_NONE
        FLUX_BACKDROP_MICA
        FLUX_BACKDROP_MICA_ALT
        FLUX_BACKDROP_ACRYLIC
        FLUX_THEME_SYSTEM
        FLUX_THEME_LIGHT
        FLUX_THEME_DARK

    FluxApp *flux_app_create(const FluxAppCfg *cfg)
    void flux_app_destroy(FluxApp *app)
    int flux_app_run(FluxApp *app)
    void flux_app_redraw(FluxApp *app)
    void flux_app_onframe(FluxApp *app, void (*cb)(void *ctx) noexcept, void *ctx)
    bint flux_app_invoke(FluxApp *app, void (*fn)(void *ctx) noexcept nogil, void *ctx)
    bint flux_app_setfocus(FluxApp *app, XtkCtrl control)


cdef extern from "fluxent/flux_host.h" nogil:
    ctypedef enum FluxPixelFormat:
        FLUX_PIXEL_BGRA8
        FLUX_PIXEL_RGBA8
        FLUX_PIXEL_BGRA8_PREMUL
        FLUX_PIXEL_RGBA8_PREMUL

    XtkResource flux_image_respath(const char *path)
    XtkResource flux_image_respixels(const void *pixels, uint32_t width, uint32_t height, uint32_t stride, FluxPixelFormat format)
    bint flux_image_resupdate(XtkResource res, const void *pixels, uint32_t width, uint32_t height, uint32_t stride, FluxPixelFormat format)
    void flux_image_resfree(XtkResource res)


cdef extern from "fluxent/flux_theme.h" nogil:
    bint flux_animations_enabled()
    void flux_anim_override(int mode)


cdef extern from "fluxent/flux_window.h" nogil:
    ctypedef struct FluxWindow:
        pass

    void flux_window_setbackdrop(FluxWindow *win, int backdrop_type)


cdef extern from "fluxent/flux_app.h" nogil:
    FluxWindow *flux_app_window(FluxApp *app)


cdef extern from "xtk/xtk.h" nogil:
    int xtk_nav_transition(int prev_index, int next_index, int mode)


cdef extern from "xent/xent_display.h" nogil:
    ctypedef struct XentColor:
        uint8_t r
        uint8_t g
        uint8_t b
        uint8_t a

    ctypedef struct XentRect:
        float x
        float y
        float w
        float h

    ctypedef struct XentLinearGrad:
        float x0
        float y0
        float x1
        float y1
        float s0
        float s1
        XentColor c0
        XentColor c1

    ctypedef struct XentStrokeStyle:
        float width
        float miter_limit
        float dash_offset
        int start_cap
        int end_cap
        int dash_cap
        int join
        const float *dashes
        uint32_t ndash

    ctypedef struct XentDlBuilder:
        pass

    ctypedef struct XentDl:
        pass

    XentDlBuilder *xent_dl_begin()
    void xent_dl_abort(XentDlBuilder *b)
    bint xent_dl_fillrect(XentDlBuilder *b, XentRect rect, XentColor color)
    bint xent_dl_strokerect(XentDlBuilder *b, XentRect rect, XentColor color, float width)
    bint xent_dl_fillrrectxy(XentDlBuilder *b, XentRect rect, float rx, float ry, XentColor color)
    bint xent_dl_strokerrectxy(XentDlBuilder *b, XentRect rect, float rx, float ry, XentColor color, float width)
    bint xent_dl_fillrectgrad(XentDlBuilder *b, XentRect rect, const XentLinearGrad *grad)
    bint xent_dl_fillellipse(XentDlBuilder *b, XentRect bounds, XentColor color)
    bint xent_dl_strokeellipse(XentDlBuilder *b, XentRect bounds, XentColor color, float width, int cap)
    bint xent_dl_strokeline(XentDlBuilder *b, float x0, float y0, float x1, float y1, XentColor color, float width, int cap)
    uint32_t xent_dl_pathbegin(XentDlBuilder *b)
    bint xent_dl_pathmove(XentDlBuilder *b, float x, float y)
    bint xent_dl_pathline(XentDlBuilder *b, float x, float y)
    bint xent_dl_pathquad(XentDlBuilder *b, float cx, float cy, float x, float y)
    bint xent_dl_pathcubic(XentDlBuilder *b, float c1x, float c1y, float c2x, float c2y, float x, float y)
    bint xent_dl_patharc(XentDlBuilder *b, float rx, float ry, float rot_deg, bint large_arc, bint sweep_cw, float x, float y)
    bint xent_dl_pathclose(XentDlBuilder *b)
    bint xent_dl_fillpath(XentDlBuilder *b, uint32_t path_idx, int rule, XentColor color)
    bint xent_dl_fillpathgrad(XentDlBuilder *b, uint32_t path_idx, int rule, const XentLinearGrad *grad)
    bint xent_dl_strokepath(XentDlBuilder *b, uint32_t path_idx, const XentStrokeStyle *stroke, XentColor color)
    bint xent_dl_strokepathgrad(XentDlBuilder *b, uint32_t path_idx, const XentStrokeStyle *stroke, const XentLinearGrad *grad)
    bint xent_dl_pushcliprect(XentDlBuilder *b, XentRect rect)
    bint xent_dl_popclip(XentDlBuilder *b)
    bint xent_dl_pushopacity(XentDlBuilder *b, float opacity)
    bint xent_dl_popopacity(XentDlBuilder *b)
    XentDl *xent_dl_end(XentDlBuilder *b)
    void xent_dl_free(XentDl *list)
    size_t xent_dl_encode(const XentDl *list, void *out_buf, size_t buf_cap)


cdef extern from "fluxent/flux_host.h" nogil:
    XtkHost *flux_app_attachhost(FluxApp *app)
    void flux_host_destroy(XtkHost *host)


cdef extern from "fluxent/flux_controls.h" nogil:
    void flux_controls_all()
