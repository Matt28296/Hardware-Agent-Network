/*
 * chipfmt: chip record parser, validator, encoder, trust and policy helpers.
 * See include/chipfmt.h and docs/firmware/chip-format-v1.md.
 * No heap, no I/O, no globals that change. Every read is bounds-checked.
 */
#include "chipfmt.h"

#include <string.h>

#define M(id) (1u << (unsigned)(id))

static const char SIG_DOMAIN[] = "chipfmt-v1"; /* 10 chars + NUL = 11 bytes signed */
#define SIG_DOMAIN_LEN (sizeof(SIG_DOMAIN)) /* includes the NUL */

/* ---- little helpers ------------------------------------------------------ */

static uint16_t rd16(const uint8_t *p) { return (uint16_t)((unsigned)p[0] | ((unsigned)p[1] << 8)); }
static uint32_t rd32(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static void wr16(uint8_t *p, uint16_t v)
{
    p[0] = (uint8_t)(v & 0xFFu);
    p[1] = (uint8_t)(v >> 8);
}
static void wr32(uint8_t *p, uint32_t v)
{
    p[0] = (uint8_t)(v & 0xFFu);
    p[1] = (uint8_t)((v >> 8) & 0xFFu);
    p[2] = (uint8_t)((v >> 16) & 0xFFu);
    p[3] = (uint8_t)((v >> 24) & 0xFFu);
}

const char *chipfmt_strerror(chipfmt_err_t e)
{
    static const char *const t[CHIPFMT_E__COUNT] = {
        "ok",
        "bad argument",
        "record truncated",
        "bad magic",
        "unsupported version",
        "unknown kind",
        "reserved flag bits set",
        "length mismatch",
        "record too large",
        "bad field framing",
        "unknown critical field",
        "duplicate field",
        "field not allowed for this kind",
        "required field missing",
        "text is not valid display-safe UTF-8",
        "value out of range",
        "bad routine",
        "unknown routine opcode",
        "reserved (forbidden) value",
        "step refers to missing data",
        "unsupported signature algorithm",
        "signature required for this kind",
        "UID-bound signature required for this kind",
        "bad NDEF or Type 2 framing",
        "output buffer too small",
        "signing failed",
    };
    if ((unsigned)e >= (unsigned)CHIPFMT_E__COUNT) return "unknown error";
    return t[e];
}

/* ---- UTF-8, display safe ------------------------------------------------- */

/* Strict UTF-8 (no overlong forms, no surrogates, max U+10FFFF) with the
 * characters that spoof or hide text on a small screen rejected: C0 and C1
 * controls (LF only if allowed), DEL, zero-width and bidirectional controls. */
static bool utf8_display_ok(const uint8_t *s, size_t n, bool allow_lf)
{
    size_t i = 0;
    while (i < n) {
        uint32_t cp;
        uint8_t b = s[i];
        if (b < 0x80u) {
            cp = b;
            i += 1;
        } else if (b >= 0xC2u && b <= 0xDFu) {
            if (i + 1 >= n || (s[i + 1] & 0xC0u) != 0x80u) return false;
            cp = ((uint32_t)(b & 0x1Fu) << 6) | (uint32_t)(s[i + 1] & 0x3Fu);
            i += 2;
        } else if (b >= 0xE0u && b <= 0xEFu) {
            if (i + 2 >= n || (s[i + 1] & 0xC0u) != 0x80u || (s[i + 2] & 0xC0u) != 0x80u) return false;
            cp = ((uint32_t)(b & 0x0Fu) << 12) | ((uint32_t)(s[i + 1] & 0x3Fu) << 6) |
                 (uint32_t)(s[i + 2] & 0x3Fu);
            if (cp < 0x800u || (cp >= 0xD800u && cp <= 0xDFFFu)) return false;
            i += 3;
        } else if (b >= 0xF0u && b <= 0xF4u) {
            if (i + 3 >= n || (s[i + 1] & 0xC0u) != 0x80u || (s[i + 2] & 0xC0u) != 0x80u ||
                (s[i + 3] & 0xC0u) != 0x80u)
                return false;
            cp = ((uint32_t)(b & 0x07u) << 18) | ((uint32_t)(s[i + 1] & 0x3Fu) << 12) |
                 ((uint32_t)(s[i + 2] & 0x3Fu) << 6) | (uint32_t)(s[i + 3] & 0x3Fu);
            if (cp < 0x10000u || cp > 0x10FFFFu) return false;
            i += 4;
        } else {
            return false;
        }
        if (cp < 0x20u) {
            if (!(allow_lf && cp == 0x0Au)) return false;
        } else if (cp == 0x7Fu || (cp >= 0x80u && cp <= 0x9Fu)) {
            return false;
        } else if (cp == 0x061Cu || (cp >= 0x200Bu && cp <= 0x200Fu) ||
                   (cp >= 0x2028u && cp <= 0x202Eu) || (cp >= 0x2060u && cp <= 0x2064u) ||
                   (cp >= 0x2066u && cp <= 0x2069u) || cp == 0xFEFFu ||
                   (cp >= 0xFFF9u && cp <= 0xFFFBu)) {
            return false;
        }
    }
    return true;
}

/* A display string: 1..max bytes, display-safe, no leading or trailing space. */
static chipfmt_err_t text_ok(const uint8_t *v, size_t len, size_t max, bool allow_lf)
{
    if (len < 1u || len > max) return CHIPFMT_E_RANGE;
    if (!utf8_display_ok(v, len, allow_lf)) return CHIPFMT_E_UTF8;
    if (v[0] == ' ' || v[len - 1u] == ' ') return CHIPFMT_E_UTF8;
    return CHIPFMT_OK;
}

/* ---- operation table ----------------------------------------------------- */

uint32_t chipfmt_tool_caps(uint8_t tool_id)
{
    switch (tool_id) {
    case CHIPFMT_TOOL_IR: return CHIPFMT_CAP_IR;
    case CHIPFMT_TOOL_SUBGHZ: return CHIPFMT_CAP_SUBGHZ;
    case CHIPFMT_TOOL_NFC: return CHIPFMT_CAP_NFC;
    case CHIPFMT_TOOL_RFID125: return CHIPFMT_CAP_RFID125;
    case CHIPFMT_TOOL_IBUTTON: return CHIPFMT_CAP_IBUTTON;
    case CHIPFMT_TOOL_GPIO:
    case CHIPFMT_TOOL_UART:
    case CHIPFMT_TOOL_LOGIC: return CHIPFMT_CAP_GPIO;
    case CHIPFMT_TOOL_BADUSB: return CHIPFMT_CAP_BADUSB;
    default: return 0;
    }
}

chipfmt_op_info chipfmt_op_lookup(uint8_t op)
{
    chipfmt_op_info r = {false, false, 0, 0, 0};
    switch (op) {
    case CHIPFMT_OP_OPEN_TOOL: r = (chipfmt_op_info){true, false, 1, 1, 0}; break;
    case CHIPFMT_OP_WAIT: r = (chipfmt_op_info){true, false, 2, 2, 0}; break;
    case CHIPFMT_OP_IR_SEND: r = (chipfmt_op_info){true, true, 1, 1, CHIPFMT_CAP_IR}; break;
    case CHIPFMT_OP_SIGNAL_SEND: r = (chipfmt_op_info){true, true, 1, 1, CHIPFMT_CAP_SUBGHZ}; break;
    case CHIPFMT_OP_NFC_EMULATE: r = (chipfmt_op_info){true, true, 1, 1, CHIPFMT_CAP_NFC}; break;
    case CHIPFMT_OP_BADUSB_RUN: r = (chipfmt_op_info){true, true, 1, 1, CHIPFMT_CAP_BADUSB}; break;
    case CHIPFMT_OP_UART_CONSOLE: r = (chipfmt_op_info){true, false, 4, 4, CHIPFMT_CAP_GPIO}; break;
    case CHIPFMT_OP_LOGIC_ARM: r = (chipfmt_op_info){true, false, 3, 3, CHIPFMT_CAP_GPIO}; break;
    case CHIPFMT_OP_GPIO_POWER: r = (chipfmt_op_info){true, true, 2, 2, CHIPFMT_CAP_GPIO}; break;
    case CHIPFMT_OP_JOIN_WIFI: r = (chipfmt_op_info){true, true, 0, 0, CHIPFMT_CAP_LINUX}; break;
    default: break;
    }
    return r;
}

/* ---- parse --------------------------------------------------------------- */

static const uint32_t ALLOWED[6] = {
    0,
    /* TOOL    */ M(CHIPFMT_F_NAME) | M(CHIPFMT_F_DESC) | M(CHIPFMT_F_CAPS) | M(CHIPFMT_F_TOOL) |
        M(CHIPFMT_F_ROUTINE) | M(CHIPFMT_F_IR) | M(CHIPFMT_F_SIGNAL) | M(CHIPFMT_F_CONTACT) |
        M(CHIPFMT_F_NOTE) | M(CHIPFMT_F_WIFI) | M(CHIPFMT_F_REF) | M(CHIPFMT_F_SEALED),
    /* PROFILE */ M(CHIPFMT_F_NAME) | M(CHIPFMT_F_DESC) | M(CHIPFMT_F_CAPS) | M(CHIPFMT_F_PROFILE) |
        M(CHIPFMT_F_IR) | M(CHIPFMT_F_SIGNAL) | M(CHIPFMT_F_CONTACT) | M(CHIPFMT_F_NOTE) |
        M(CHIPFMT_F_WIFI) | M(CHIPFMT_F_REF) | M(CHIPFMT_F_SEALED),
    /* ABILITY */ M(CHIPFMT_F_NAME) | M(CHIPFMT_F_DESC) | M(CHIPFMT_F_CAPS) | M(CHIPFMT_F_ABILITY) |
        M(CHIPFMT_F_NOTE) | M(CHIPFMT_F_REF),
    /* KEY     */ M(CHIPFMT_F_NAME) | M(CHIPFMT_F_DESC) | M(CHIPFMT_F_KEYCHIP),
    /* LINK    */ M(CHIPFMT_F_NAME) | M(CHIPFMT_F_DESC) | M(CHIPFMT_F_LINKCHIP),
};

static chipfmt_err_t parse_routine(const uint8_t *v, size_t len, chipfmt_chip *c)
{
    size_t pos = 1, i, n;
    if (len < 1u) return CHIPFMT_E_STEPS;
    n = v[0];
    if (n < 1u || n > CHIPFMT_MAX_STEPS) return CHIPFMT_E_STEPS;
    for (i = 0; i < n; i++) {
        uint8_t op, alen;
        chipfmt_op_info info;
        if (len - pos < 2u) return CHIPFMT_E_STEPS;
        op = v[pos];
        alen = v[pos + 1u];
        pos += 2u;
        if (alen > CHIPFMT_MAX_STEP_ARGS || (size_t)alen > len - pos) return CHIPFMT_E_STEPS;
        if (op >= 0x80u) return CHIPFMT_E_FORBIDDEN;
        info = chipfmt_op_lookup(op);
        if (!info.valid) return CHIPFMT_E_OPCODE;
        if (alen < info.min_args || alen > info.max_args) return CHIPFMT_E_RANGE;
        c->steps[i].op = op;
        c->steps[i].nargs = alen;
        c->steps[i].needs_gate = info.needs_gate;
        if (alen) memcpy(c->steps[i].arg, v + pos, alen);
        pos += alen;
    }
    if (pos != len) return CHIPFMT_E_STEPS;
    c->n_steps = (uint8_t)n;
    return CHIPFMT_OK;
}

static chipfmt_err_t check_steps(const chipfmt_chip *c)
{
    size_t i;
    for (i = 0; i < c->n_steps; i++) {
        const chipfmt_step *s = &c->steps[i];
        switch (s->op) {
        case CHIPFMT_OP_OPEN_TOOL:
            if (s->arg[0] < 1u || s->arg[0] > CHIPFMT_TOOL_MAX) return CHIPFMT_E_RANGE;
            break;
        case CHIPFMT_OP_WAIT: {
            uint16_t ms = rd16(s->arg);
            if (ms < 1u || ms > 30000u) return CHIPFMT_E_RANGE;
            break;
        }
        case CHIPFMT_OP_IR_SEND:
            if (s->arg[0] >= c->n_ir) return CHIPFMT_E_INDEX;
            break;
        case CHIPFMT_OP_SIGNAL_SEND:
            if (s->arg[0] >= c->n_signals) return CHIPFMT_E_INDEX;
            break;
        case CHIPFMT_OP_NFC_EMULATE:
        case CHIPFMT_OP_BADUSB_RUN:
            if (s->arg[0] >= c->n_refs) return CHIPFMT_E_INDEX;
            break;
        case CHIPFMT_OP_UART_CONSOLE: {
            uint32_t baud = rd32(s->arg);
            if (baud < 1200u || baud > 3000000u) return CHIPFMT_E_RANGE;
            break;
        }
        case CHIPFMT_OP_LOGIC_ARM: {
            uint16_t ksps = rd16(s->arg + 1);
            if (s->arg[0] < 1u || s->arg[0] > 15u || ksps < 1u || ksps > 1000u) return CHIPFMT_E_RANGE;
            break;
        }
        case CHIPFMT_OP_GPIO_POWER:
            if (s->arg[0] < 1u || s->arg[0] > 2u || s->arg[1] > 1u) return CHIPFMT_E_RANGE;
            break;
        case CHIPFMT_OP_JOIN_WIFI:
            if (!c->has_wifi) return CHIPFMT_E_INDEX;
            break;
        default: return CHIPFMT_E_OPCODE;
        }
    }
    return CHIPFMT_OK;
}

static chipfmt_err_t parse_ir(const uint8_t *v, size_t len, chipfmt_chip *c)
{
    chipfmt_ir *ir;
    if (c->n_ir >= CHIPFMT_MAX_IR) return CHIPFMT_E_FIELD_DUP;
    if (len < 1u) return CHIPFMT_E_RANGE;
    ir = &c->ir[c->n_ir];
    ir->proto = v[0];
    if (v[0] == CHIPFMT_IR_RAW) {
        size_t n, i;
        if (len < 3u) return CHIPFMT_E_RANGE;
        n = v[2];
        if (v[1] < 30u || v[1] > 60u || n < 2u || n > CHIPFMT_IR_RAW_MAX || (n & 1u) != 0u ||
            len != 3u + 2u * n)
            return CHIPFMT_E_RANGE;
        for (i = 0; i < n; i++)
            if (rd16(v + 3u + 2u * i) == 0u) return CHIPFMT_E_RANGE;
        ir->carrier_khz = v[1];
        ir->n_raw = (uint8_t)n;
        ir->raw = v + 3;
    } else if (v[0] >= CHIPFMT_IR_NEC && v[0] <= CHIPFMT_IR_RCA) {
        if (len != 10u || v[9] > 10u) return CHIPFMT_E_RANGE;
        ir->addr = rd32(v + 1);
        ir->cmd = rd32(v + 5);
        ir->repeat = v[9];
    } else {
        return CHIPFMT_E_RANGE;
    }
    c->n_ir++;
    return CHIPFMT_OK;
}

static chipfmt_err_t parse_field(uint8_t id, const uint8_t *v, size_t len, chipfmt_chip *c)
{
    chipfmt_err_t e;
    switch (id) {
    case CHIPFMT_F_NAME:
        e = text_ok(v, len, CHIPFMT_NAME_MAX, false);
        if (e) return e;
        c->name.p = v;
        c->name.len = (uint8_t)len;
        return CHIPFMT_OK;
    case CHIPFMT_F_DESC:
        e = text_ok(v, len, CHIPFMT_DESC_MAX, false);
        if (e) return e;
        c->desc.p = v;
        c->desc.len = (uint8_t)len;
        return CHIPFMT_OK;
    case CHIPFMT_F_NOTE:
        e = text_ok(v, len, CHIPFMT_NOTE_MAX, true);
        if (e) return e;
        c->note.p = v;
        c->note.len = (uint8_t)len;
        return CHIPFMT_OK;
    case CHIPFMT_F_CONTACT:
        e = text_ok(v, len, CHIPFMT_CONTACT_MAX, true);
        if (e) return e;
        c->contact.p = v;
        c->contact.len = (uint8_t)len;
        return CHIPFMT_OK;
    case CHIPFMT_F_CAPS:
        if (len != 4u) return CHIPFMT_E_RANGE;
        c->has_caps = true;
        c->caps = rd32(v);
        return CHIPFMT_OK;
    case CHIPFMT_F_TOOL:
        if (len < 1u || v[0] < 1u || v[0] > CHIPFMT_TOOL_MAX) return CHIPFMT_E_RANGE;
        if (len > 1u) {
            e = text_ok(v + 1, len - 1u, CHIPFMT_NAME_MAX, false);
            if (e) return e;
            c->tool_preset.p = v + 1;
            c->tool_preset.len = (uint8_t)(len - 1u);
        }
        c->has_tool = true;
        c->tool_id = v[0];
        return CHIPFMT_OK;
    case CHIPFMT_F_ROUTINE: return parse_routine(v, len, c);
    case CHIPFMT_F_PROFILE: {
        size_t n, i, j;
        if (len == 0u || len % 3u != 0u) return CHIPFMT_E_RANGE;
        n = len / 3u;
        if (n > CHIPFMT_MAX_PROFILE) return CHIPFMT_E_RANGE;
        for (i = 0; i < n; i++) {
            uint8_t key = v[3u * i];
            uint16_t val = rd16(v + 3u * i + 1u);
            if (key >= 0xF0u) return CHIPFMT_E_FORBIDDEN;
            switch (key) {
            case CHIPFMT_PK_BRIGHTNESS:
            case CHIPFMT_PK_VOLUME:
            case CHIPFMT_PK_LED_BRIGHTNESS:
                if (val > 100u) return CHIPFMT_E_RANGE;
                break;
            case CHIPFMT_PK_THEME:
                if (val > 15u) return CHIPFMT_E_RANGE;
                break;
            case CHIPFMT_PK_VIBRATION:
                if (val > 1u) return CHIPFMT_E_RANGE;
                break;
            case CHIPFMT_PK_SCREEN_TIMEOUT:
                if (val > 600u) return CHIPFMT_E_RANGE;
                break;
            case CHIPFMT_PK_IR_REPEAT:
                if (val < 1u || val > 10u) return CHIPFMT_E_RANGE;
                break;
            default: return CHIPFMT_E_RANGE;
            }
            for (j = 0; j < i; j++)
                if (c->settings[j].key == key) return CHIPFMT_E_FIELD_DUP;
            c->settings[i].key = key;
            c->settings[i].value = val;
            c->n_settings = (uint8_t)(i + 1u);
        }
        return CHIPFMT_OK;
    }
    case CHIPFMT_F_ABILITY:
        if (len != 4u) return CHIPFMT_E_RANGE;
        c->has_ability = true;
        c->ability_id = rd16(v);
        c->ability_param = rd16(v + 2);
        return CHIPFMT_OK;
    case CHIPFMT_F_IR: return parse_ir(v, len, c);
    case CHIPFMT_F_SIGNAL: {
        chipfmt_signal *s;
        if (c->n_signals >= CHIPFMT_MAX_SIGNALS) return CHIPFMT_E_FIELD_DUP;
        if (len < 2u || len > 64u || v[0] == 0u) return CHIPFMT_E_RANGE;
        s = &c->signals[c->n_signals++];
        s->cls = v[0];
        s->body = v + 1;
        s->len = (uint8_t)(len - 1u);
        return CHIPFMT_OK;
    }
    case CHIPFMT_F_WIFI: {
        size_t sl;
        if (len < 3u) return CHIPFMT_E_RANGE;
        sl = v[1];
        if (v[0] > 2u || sl < 1u || sl > CHIPFMT_SSID_MAX || len != 2u + sl) return CHIPFMT_E_RANGE;
        e = text_ok(v + 2, sl, CHIPFMT_SSID_MAX, false);
        if (e) return e;
        c->has_wifi = true;
        c->wifi_security = v[0];
        c->wifi_ssid.p = v + 2;
        c->wifi_ssid.len = (uint8_t)sl;
        return CHIPFMT_OK;
    }
    case CHIPFMT_F_REF: {
        chipfmt_ref *r;
        if (c->n_refs >= CHIPFMT_MAX_REFS) return CHIPFMT_E_FIELD_DUP;
        if (len != 37u || v[0] != 1u) return CHIPFMT_E_RANGE;
        r = &c->refs[c->n_refs];
        r->kind = v[0];
        r->size = rd32(v + 1);
        if (r->size < 1u || r->size > CHIPFMT_REF_SIZE_MAX) return CHIPFMT_E_RANGE;
        memcpy(r->hash, v + 5, 32);
        c->n_refs++;
        return CHIPFMT_OK;
    }
    case CHIPFMT_F_SEALED: {
        chipfmt_sealed *s;
        size_t n;
        if (c->n_sealed >= CHIPFMT_MAX_SEALED) return CHIPFMT_E_FIELD_DUP;
        if (len <= CHIPFMT_SEALED_FIXED) return CHIPFMT_E_RANGE;
        n = len - CHIPFMT_SEALED_FIXED;
        if (n > CHIPFMT_SEALED_CT_MAX || v[0] < 1u || v[0] > CHIPFMT_SEAL_GENERIC) return CHIPFMT_E_RANGE;
        s = &c->sealed[c->n_sealed];
        s->purpose = v[0];
        memcpy(s->recipient_key_id, v + 1, 8);
        memcpy(s->eph_pk, v + 9, 32);
        memcpy(s->nonce, v + 41, 24);
        memcpy(s->mac, v + 65, 16);
        s->ct = v + CHIPFMT_SEALED_FIXED;
        s->ct_len = (uint8_t)n;
        c->n_sealed++;
        return CHIPFMT_OK;
    }
    case CHIPFMT_F_KEYCHIP:
        if (len != 5u) return CHIPFMT_E_RANGE;
        if (v[0] == 0u || (v[0] & ~CHIPFMT_KEYMODE_ALL) != 0u || rd16(v + 1) > 3600u || v[3] > 4u ||
            v[4] != 0u)
            return CHIPFMT_E_RANGE;
        c->has_keychip = true;
        c->key_modes = v[0];
        c->key_window_s = rd16(v + 1);
        c->key_auth_slot = v[3];
        return CHIPFMT_OK;
    case CHIPFMT_F_LINKCHIP:
        if (len != 10u || v[8] != 3u || v[9] > 4u) return CHIPFMT_E_RANGE;
        c->has_linkchip = true;
        memcpy(c->link_fp, v, 8);
        c->link_secure_file = v[8];
        c->link_auth_slot = v[9];
        return CHIPFMT_OK;
    default: return CHIPFMT_E_FIELD_CRITICAL;
    }
}

static chipfmt_err_t parse_inner(const uint8_t *rec, size_t len, chipfmt_chip *c)
{
    size_t body_len, expected, pos, end;
    uint32_t seen = 0;
    uint8_t flags, kind;
    bool is_signed;
    chipfmt_err_t e;
    unsigned i;

    if (len > CHIPFMT_MAX_RECORD) return CHIPFMT_E_SIZE;
    if (len < CHIPFMT_HEADER_LEN) return CHIPFMT_E_TRUNCATED;
    if (rec[0] != CHIPFMT_MAGIC0 || rec[1] != CHIPFMT_MAGIC1) return CHIPFMT_E_MAGIC;
    if (rec[2] != CHIPFMT_VERSION_MAJOR) return CHIPFMT_E_VERSION;
    kind = rec[4];
    flags = rec[5];
    if (kind < CHIPFMT_KIND_TOOL || kind > CHIPFMT_KIND_LINK) return CHIPFMT_E_KIND;
    if ((flags & CHIPFMT_FLAG_RESERVED) != 0u) return CHIPFMT_E_FLAGS;
    is_signed = (flags & CHIPFMT_FLAG_SIGNED) != 0u;
    body_len = rd16(rec + 6);
    expected = (size_t)CHIPFMT_HEADER_LEN + body_len + (is_signed ? (size_t)CHIPFMT_SIG_TRAILER_LEN : 0u);
    if (len < expected) return CHIPFMT_E_TRUNCATED;
    if (len > expected) return CHIPFMT_E_LENGTH;
    if (kind == CHIPFMT_KIND_KEY || kind == CHIPFMT_KIND_LINK) {
        if (!is_signed) return CHIPFMT_E_SIG_REQUIRED;
        if ((flags & CHIPFMT_FLAG_UID_BOUND) == 0u) return CHIPFMT_E_UID_REQUIRED;
    }
    if ((flags & CHIPFMT_FLAG_UID_BOUND) != 0u && !is_signed) return CHIPFMT_E_SIG_REQUIRED;

    c->ver_major = rec[2];
    c->ver_minor = rec[3];
    c->kind = kind;
    c->flags = flags;
    memcpy(c->chip_id, rec + 8, CHIPFMT_ID_LEN);

    pos = CHIPFMT_HEADER_LEN;
    end = (size_t)CHIPFMT_HEADER_LEN + body_len;
    while (pos < end) {
        uint8_t id;
        size_t l;
        if (end - pos < 2u) return CHIPFMT_E_FIELD;
        id = rec[pos];
        l = rec[pos + 1u];
        pos += 2u;
        if (l > end - pos) return CHIPFMT_E_FIELD;
        if (id == 0u) return CHIPFMT_E_FIELD;
        if (id >= 0x80u) {
            if (c->n_ignored < 255u) c->n_ignored++;
        } else {
            if (id > CHIPFMT_F_LINKCHIP) return CHIPFMT_E_FIELD_CRITICAL;
            if ((ALLOWED[kind] & M(id)) == 0u) return CHIPFMT_E_FIELD_NOT_ALLOWED;
            if (id != CHIPFMT_F_IR && id != CHIPFMT_F_SIGNAL && id != CHIPFMT_F_REF &&
                id != CHIPFMT_F_SEALED) {
                if ((seen & M(id)) != 0u) return CHIPFMT_E_FIELD_DUP;
                seen |= M(id);
            }
            e = parse_field(id, rec + pos, l, c);
            if (e != CHIPFMT_OK) return e;
        }
        pos += l;
    }

    if ((seen & M(CHIPFMT_F_NAME)) == 0u) return CHIPFMT_E_FIELD_MISSING;
    switch (kind) {
    case CHIPFMT_KIND_TOOL:
        if ((seen & (M(CHIPFMT_F_TOOL) | M(CHIPFMT_F_ROUTINE))) == 0u) return CHIPFMT_E_FIELD_MISSING;
        if ((seen & M(CHIPFMT_F_TOOL)) != 0u && (seen & M(CHIPFMT_F_ROUTINE)) != 0u)
            return CHIPFMT_E_FIELD_NOT_ALLOWED;
        break;
    case CHIPFMT_KIND_PROFILE:
        if ((seen & M(CHIPFMT_F_PROFILE)) == 0u) return CHIPFMT_E_FIELD_MISSING;
        break;
    case CHIPFMT_KIND_ABILITY:
        if ((seen & M(CHIPFMT_F_ABILITY)) == 0u) return CHIPFMT_E_FIELD_MISSING;
        break;
    case CHIPFMT_KIND_KEY:
        if ((seen & M(CHIPFMT_F_KEYCHIP)) == 0u) return CHIPFMT_E_FIELD_MISSING;
        break;
    default:
        if ((seen & M(CHIPFMT_F_LINKCHIP)) == 0u) return CHIPFMT_E_FIELD_MISSING;
        break;
    }

    e = check_steps(c);
    if (e != CHIPFMT_OK) return e;
    if (c->has_wifi && c->wifi_security != 0u) {
        bool have = false;
        for (i = 0; i < c->n_sealed; i++)
            if (c->sealed[i].purpose == CHIPFMT_SEAL_WIFI_PSK) have = true;
        if (!have) return CHIPFMT_E_FIELD_MISSING;
    }

    c->signed_ptr = rec;
    c->signed_len = end;
    if (is_signed) {
        const uint8_t *t = rec + end;
        if (t[0] != CHIPFMT_SIG_ALG_ED25519) return CHIPFMT_E_SIG_ALG;
        c->has_sig = true;
        c->sig_alg = t[0];
        memcpy(c->sig_key_id, t + 1, CHIPFMT_KEYID_LEN);
        memcpy(c->sig, t + 1 + CHIPFMT_KEYID_LEN, CHIPFMT_SIG_LEN);
    }
    return CHIPFMT_OK;
}

chipfmt_err_t chipfmt_parse(const uint8_t *rec, size_t len, chipfmt_chip *out)
{
    chipfmt_err_t e;
    if (out == NULL) return CHIPFMT_E_ARG;
    memset(out, 0, sizeof *out);
    if (rec == NULL) return CHIPFMT_E_ARG;
    e = parse_inner(rec, len, out);
    if (e != CHIPFMT_OK) memset(out, 0, sizeof *out);
    return e;
}

uint32_t chipfmt_required_caps(const chipfmt_chip *c)
{
    uint32_t caps = c->has_caps ? c->caps : 0u;
    size_t i;
    if (c->has_tool) caps |= chipfmt_tool_caps(c->tool_id);
    for (i = 0; i < c->n_steps; i++) {
        const chipfmt_step *s = &c->steps[i];
        if (s->op == CHIPFMT_OP_OPEN_TOOL)
            caps |= chipfmt_tool_caps(s->arg[0]);
        else
            caps |= chipfmt_op_lookup(s->op).caps;
    }
    return caps;
}

/* ---- signature, trust, policy -------------------------------------------- */

size_t chipfmt_sign_input(const uint8_t *rec_signed_part, size_t signed_len, bool uid_bound,
                          const uint8_t *uid, size_t uid_len, uint8_t *out, size_t cap)
{
    size_t n = 0, need;
    if (rec_signed_part == NULL || out == NULL) return 0;
    if (uid_bound && (uid == NULL || uid_len == 0u || uid_len > CHIPFMT_MAX_UID)) return 0;
    need = SIG_DOMAIN_LEN + (uid_bound ? 1u + uid_len : 0u) + signed_len;
    if (need > cap) return 0;
    memcpy(out, SIG_DOMAIN, SIG_DOMAIN_LEN);
    n = SIG_DOMAIN_LEN;
    if (uid_bound) {
        out[n++] = (uint8_t)uid_len;
        memcpy(out + n, uid, uid_len);
        n += uid_len;
    }
    memcpy(out + n, rec_signed_part, signed_len);
    return n + signed_len;
}

chipfmt_trust_t chipfmt_verify(const chipfmt_chip *c, const uint8_t *uid, size_t uid_len,
                               chipfmt_verify_fn fn, void *ctx, uint8_t *scratch, size_t scratch_len)
{
    size_t n;
    int r;
    bool bound;
    if (c == NULL || !c->has_sig) return CHIPFMT_TRUST_UNSIGNED;
    if (fn == NULL || scratch == NULL) return CHIPFMT_TRUST_BAD_SIGNATURE;
    bound = (c->flags & CHIPFMT_FLAG_UID_BOUND) != 0u;
    n = chipfmt_sign_input(c->signed_ptr, c->signed_len, bound, uid, uid_len, scratch, scratch_len);
    if (n == 0u) return CHIPFMT_TRUST_BAD_SIGNATURE;
    r = fn(ctx, c->sig_key_id, scratch, n, c->sig);
    if (r == 1) return CHIPFMT_TRUST_OWNER;
    if (r == -1) return CHIPFMT_TRUST_UNKNOWN_KEY;
    return CHIPFMT_TRUST_BAD_SIGNATURE;
}

uint32_t chipfmt_features(const chipfmt_chip *c, chipfmt_trust_t trust)
{
    uint32_t f = CHIPFMT_USE_DISPLAY;
    bool owner = (trust == CHIPFMT_TRUST_OWNER);
    bool data = (c->n_ir != 0u || c->n_signals != 0u);
    if (c->kind == CHIPFMT_KIND_KEY || c->kind == CHIPFMT_KIND_LINK) {
        if (owner) f |= (c->has_keychip ? CHIPFMT_USE_KEYCHIP : 0u) | (c->has_linkchip ? CHIPFMT_USE_LINK : 0u);
        return f;
    }
    if (c->has_tool) f |= CHIPFMT_USE_OPEN_TOOL;
    if (data) f |= CHIPFMT_USE_IMPORT_UNTRUSTED;
    if (c->has_ability && c->ability_id < 0x8000u) f |= CHIPFMT_USE_ABILITY_COSMETIC;
    if (owner) {
        if (c->n_steps != 0u) f |= CHIPFMT_USE_ROUTINE;
        if (c->n_settings != 0u) f |= CHIPFMT_USE_PROFILE;
        if (c->has_ability && c->ability_id >= 0x8000u) f |= CHIPFMT_USE_ABILITY_SKILL;
        if (data || c->n_refs != 0u) f |= CHIPFMT_USE_DATA_OWNER;
        if (c->has_wifi) f |= CHIPFMT_USE_WIFI;
        if (c->n_sealed != 0u) f |= CHIPFMT_USE_UNSEAL;
    }
    return f;
}

/* ---- encoder ------------------------------------------------------------- */

void chipfmt_b_init(chipfmt_builder *b, uint8_t *buf, size_t cap, uint8_t kind, uint8_t flags,
                    const uint8_t chip_id[CHIPFMT_ID_LEN])
{
    memset(b, 0, sizeof *b);
    b->buf = buf;
    b->cap = cap;
    b->flags = flags;
    if (buf == NULL || chip_id == NULL) {
        b->err = CHIPFMT_E_ARG;
        return;
    }
    if (cap < CHIPFMT_HEADER_LEN) {
        b->err = CHIPFMT_E_NOSPACE;
        return;
    }
    buf[0] = CHIPFMT_MAGIC0;
    buf[1] = CHIPFMT_MAGIC1;
    buf[2] = CHIPFMT_VERSION_MAJOR;
    buf[3] = CHIPFMT_VERSION_MINOR;
    buf[4] = kind;
    buf[5] = flags;
    wr16(buf + 6, 0);
    memcpy(buf + 8, chip_id, CHIPFMT_ID_LEN);
    b->len = CHIPFMT_HEADER_LEN;
}

void chipfmt_b_field(chipfmt_builder *b, uint8_t id, const void *val, size_t len)
{
    if (b->err != CHIPFMT_OK) return;
    if (len > 255u) {
        b->err = CHIPFMT_E_FIELD;
        return;
    }
    if (len != 0u && val == NULL) {
        b->err = CHIPFMT_E_ARG;
        return;
    }
    if (b->len + 2u + len > b->cap) {
        b->err = CHIPFMT_E_NOSPACE;
        return;
    }
    b->buf[b->len++] = id;
    b->buf[b->len++] = (uint8_t)len;
    if (len != 0u) memcpy(b->buf + b->len, val, len);
    b->len += len;
}

static void b_str(chipfmt_builder *b, uint8_t id, const char *s)
{
    if (s == NULL) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_ARG;
        return;
    }
    chipfmt_b_field(b, id, s, strlen(s));
}
void chipfmt_b_name(chipfmt_builder *b, const char *s) { b_str(b, CHIPFMT_F_NAME, s); }
void chipfmt_b_desc(chipfmt_builder *b, const char *s) { b_str(b, CHIPFMT_F_DESC, s); }
void chipfmt_b_note(chipfmt_builder *b, const char *s) { b_str(b, CHIPFMT_F_NOTE, s); }
void chipfmt_b_contact(chipfmt_builder *b, const char *s) { b_str(b, CHIPFMT_F_CONTACT, s); }

void chipfmt_b_caps(chipfmt_builder *b, uint32_t caps)
{
    uint8_t v[4];
    wr32(v, caps);
    chipfmt_b_field(b, CHIPFMT_F_CAPS, v, 4);
}

void chipfmt_b_tool(chipfmt_builder *b, uint8_t tool_id, const char *preset_or_null)
{
    uint8_t v[1 + 255];
    size_t n = 0;
    v[0] = tool_id;
    if (preset_or_null != NULL) {
        n = strlen(preset_or_null);
        if (n > 254u) {
            if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_RANGE;
            return;
        }
        memcpy(v + 1, preset_or_null, n);
    }
    chipfmt_b_field(b, CHIPFMT_F_TOOL, v, 1u + n);
}

void chipfmt_b_routine(chipfmt_builder *b, const chipfmt_step *steps, size_t n)
{
    uint8_t v[1 + CHIPFMT_MAX_STEPS * (2 + CHIPFMT_MAX_STEP_ARGS)];
    size_t i, pos = 1;
    if (steps == NULL || n < 1u || n > CHIPFMT_MAX_STEPS) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_STEPS;
        return;
    }
    v[0] = (uint8_t)n;
    for (i = 0; i < n; i++) {
        if (steps[i].nargs > CHIPFMT_MAX_STEP_ARGS) {
            if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_STEPS;
            return;
        }
        v[pos++] = steps[i].op;
        v[pos++] = steps[i].nargs;
        memcpy(v + pos, steps[i].arg, steps[i].nargs);
        pos += steps[i].nargs;
    }
    chipfmt_b_field(b, CHIPFMT_F_ROUTINE, v, pos);
}

void chipfmt_b_profile(chipfmt_builder *b, const chipfmt_setting *s, size_t n)
{
    uint8_t v[3 * CHIPFMT_MAX_PROFILE];
    size_t i;
    if (s == NULL || n < 1u || n > CHIPFMT_MAX_PROFILE) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_RANGE;
        return;
    }
    for (i = 0; i < n; i++) {
        v[3u * i] = s[i].key;
        wr16(v + 3u * i + 1u, s[i].value);
    }
    chipfmt_b_field(b, CHIPFMT_F_PROFILE, v, 3u * n);
}

void chipfmt_b_ability(chipfmt_builder *b, uint16_t id, uint16_t param)
{
    uint8_t v[4];
    wr16(v, id);
    wr16(v + 2, param);
    chipfmt_b_field(b, CHIPFMT_F_ABILITY, v, 4);
}

void chipfmt_b_ir(chipfmt_builder *b, uint8_t proto, uint32_t addr, uint32_t cmd, uint8_t repeat)
{
    uint8_t v[10];
    v[0] = proto;
    wr32(v + 1, addr);
    wr32(v + 5, cmd);
    v[9] = repeat;
    chipfmt_b_field(b, CHIPFMT_F_IR, v, 10);
}

void chipfmt_b_ir_raw(chipfmt_builder *b, uint8_t carrier_khz, const uint16_t *dur, size_t n)
{
    uint8_t v[3 + 2 * 120];
    size_t i;
    if (dur == NULL || n > 120u) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_RANGE;
        return;
    }
    v[0] = CHIPFMT_IR_RAW;
    v[1] = carrier_khz;
    v[2] = (uint8_t)n;
    for (i = 0; i < n; i++) wr16(v + 3u + 2u * i, dur[i]);
    chipfmt_b_field(b, CHIPFMT_F_IR, v, 3u + 2u * n);
}

void chipfmt_b_signal(chipfmt_builder *b, uint8_t cls, const uint8_t *body, size_t len)
{
    uint8_t v[255];
    if (len > 250u || (len != 0u && body == NULL)) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_RANGE;
        return;
    }
    v[0] = cls;
    if (len) memcpy(v + 1, body, len);
    chipfmt_b_field(b, CHIPFMT_F_SIGNAL, v, 1u + len);
}

void chipfmt_b_wifi(chipfmt_builder *b, uint8_t security, const char *ssid)
{
    uint8_t v[2 + 255];
    size_t n;
    if (ssid == NULL || (n = strlen(ssid)) > 200u) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_RANGE;
        return;
    }
    v[0] = security;
    v[1] = (uint8_t)n;
    memcpy(v + 2, ssid, n);
    chipfmt_b_field(b, CHIPFMT_F_WIFI, v, 2u + n);
}

void chipfmt_b_ref(chipfmt_builder *b, uint8_t kind, uint32_t size, const uint8_t hash[32])
{
    uint8_t v[37];
    if (hash == NULL) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_ARG;
        return;
    }
    v[0] = kind;
    wr32(v + 1, size);
    memcpy(v + 5, hash, 32);
    chipfmt_b_field(b, CHIPFMT_F_REF, v, 37);
}

void chipfmt_b_sealed(chipfmt_builder *b, uint8_t purpose, const uint8_t recipient_key_id[8],
                      const uint8_t eph_pk[32], const uint8_t nonce[24], const uint8_t mac[16],
                      const uint8_t *ct, size_t ct_len)
{
    uint8_t v[CHIPFMT_SEALED_FIXED + 160];
    if (recipient_key_id == NULL || eph_pk == NULL || nonce == NULL || mac == NULL || ct == NULL ||
        ct_len > 160u) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_ARG;
        return;
    }
    v[0] = purpose;
    memcpy(v + 1, recipient_key_id, 8);
    memcpy(v + 9, eph_pk, 32);
    memcpy(v + 41, nonce, 24);
    memcpy(v + 65, mac, 16);
    memcpy(v + CHIPFMT_SEALED_FIXED, ct, ct_len);
    chipfmt_b_field(b, CHIPFMT_F_SEALED, v, CHIPFMT_SEALED_FIXED + ct_len);
}

void chipfmt_b_keychip(chipfmt_builder *b, uint8_t modes, uint16_t window_s, uint8_t auth_slot)
{
    uint8_t v[5];
    v[0] = modes;
    wr16(v + 1, window_s);
    v[3] = auth_slot;
    v[4] = 0;
    chipfmt_b_field(b, CHIPFMT_F_KEYCHIP, v, 5);
}

void chipfmt_b_linkchip(chipfmt_builder *b, const uint8_t fp[8], uint8_t secure_file, uint8_t auth_slot)
{
    uint8_t v[10];
    if (fp == NULL) {
        if (b->err == CHIPFMT_OK) b->err = CHIPFMT_E_ARG;
        return;
    }
    memcpy(v, fp, 8);
    v[8] = secure_file;
    v[9] = auth_slot;
    chipfmt_b_field(b, CHIPFMT_F_LINKCHIP, v, 10);
}

chipfmt_err_t chipfmt_b_finish(chipfmt_builder *b, size_t *out_len)
{
    chipfmt_chip tmp;
    chipfmt_err_t e;
    if (b->err != CHIPFMT_OK) return b->err;
    if ((b->flags & CHIPFMT_FLAG_SIGNED) != 0u) return CHIPFMT_E_ARG;
    wr16(b->buf + 6, (uint16_t)(b->len - CHIPFMT_HEADER_LEN));
    e = chipfmt_parse(b->buf, b->len, &tmp);
    if (e != CHIPFMT_OK) return e;
    if (out_len) *out_len = b->len;
    return CHIPFMT_OK;
}

chipfmt_err_t chipfmt_b_finish_signed(chipfmt_builder *b, const uint8_t key_id[CHIPFMT_KEYID_LEN],
                                      chipfmt_sign_fn sign, void *ctx, const uint8_t *uid,
                                      size_t uid_len, uint8_t *scratch, size_t scratch_len,
                                      size_t *out_len)
{
    chipfmt_chip tmp;
    chipfmt_err_t e;
    size_t n, body_len;
    bool bound;
    if (b->err != CHIPFMT_OK) return b->err;
    if ((b->flags & CHIPFMT_FLAG_SIGNED) == 0u || key_id == NULL || sign == NULL || scratch == NULL)
        return CHIPFMT_E_ARG;
    body_len = b->len - CHIPFMT_HEADER_LEN;
    if (body_len > 0xFFFFu) return CHIPFMT_E_SIZE;
    if (b->len + CHIPFMT_SIG_TRAILER_LEN > b->cap) return CHIPFMT_E_NOSPACE;
    wr16(b->buf + 6, (uint16_t)body_len);
    bound = (b->flags & CHIPFMT_FLAG_UID_BOUND) != 0u;
    n = chipfmt_sign_input(b->buf, b->len, bound, uid, uid_len, scratch, scratch_len);
    if (n == 0u) return bound && (uid == NULL || uid_len == 0u) ? CHIPFMT_E_ARG : CHIPFMT_E_NOSPACE;
    b->buf[b->len] = CHIPFMT_SIG_ALG_ED25519;
    memcpy(b->buf + b->len + 1, key_id, CHIPFMT_KEYID_LEN);
    if (sign(ctx, scratch, n, b->buf + b->len + 1 + CHIPFMT_KEYID_LEN) != 0) return CHIPFMT_E_SIGN;
    b->len += CHIPFMT_SIG_TRAILER_LEN;
    e = chipfmt_parse(b->buf, b->len, &tmp);
    if (e != CHIPFMT_OK) return e;
    if (out_len) *out_len = b->len;
    return CHIPFMT_OK;
}

/* ---- NDEF and Type 2 ----------------------------------------------------- */

#define NDEF_MB 0x80u
#define NDEF_ME 0x40u
#define NDEF_CF 0x20u
#define NDEF_SR 0x10u
#define NDEF_IL 0x08u
#define NDEF_TNF_WELL_KNOWN 0x01u
#define NDEF_TNF_EXTERNAL 0x04u

chipfmt_err_t chipfmt_ndef_build(const uint8_t *rec, size_t rec_len, const char *label_text,
                                 uint8_t *out, size_t cap, size_t *out_len)
{
    static const char ext[] = CHIPFMT_NDEF_EXT_TYPE;
    const size_t ext_len = sizeof(ext) - 1u;
    size_t n = 0, label_len = 0, need;
    bool have_label = (label_text != NULL);
    bool sr2;
    if (rec == NULL || out == NULL || rec_len == 0u || rec_len > CHIPFMT_MAX_RECORD) return CHIPFMT_E_ARG;
    if (have_label) {
        label_len = strlen(label_text);
        if (label_len == 0u || label_len > 250u - 3u) return CHIPFMT_E_SIZE;
    }
    sr2 = rec_len <= 255u;
    need = (have_label ? 3u + 1u + (3u + label_len) : 0u) + 1u + 1u + (sr2 ? 1u : 4u) + ext_len + rec_len;
    if (need > cap) return CHIPFMT_E_NOSPACE;
    if (have_label) {
        out[n++] = (uint8_t)(NDEF_MB | NDEF_SR | NDEF_TNF_WELL_KNOWN);
        out[n++] = 1;
        out[n++] = (uint8_t)(3u + label_len);
        out[n++] = 'T';
        out[n++] = 0x02; /* UTF-8, language code length 2 */
        out[n++] = 'e';
        out[n++] = 'n';
        memcpy(out + n, label_text, label_len);
        n += label_len;
    }
    out[n++] = (uint8_t)((have_label ? 0u : NDEF_MB) | NDEF_ME | (sr2 ? NDEF_SR : 0u) | NDEF_TNF_EXTERNAL);
    out[n++] = (uint8_t)ext_len;
    if (sr2) {
        out[n++] = (uint8_t)rec_len;
    } else {
        out[n++] = 0;
        out[n++] = 0;
        out[n++] = (uint8_t)(rec_len >> 8);
        out[n++] = (uint8_t)(rec_len & 0xFFu);
    }
    memcpy(out + n, ext, ext_len);
    n += ext_len;
    memcpy(out + n, rec, rec_len);
    n += rec_len;
    if (out_len) *out_len = n;
    return CHIPFMT_OK;
}

chipfmt_err_t chipfmt_ndef_extract(const uint8_t *p, size_t len, const uint8_t **rec, size_t *rec_len,
                                   const uint8_t **label, size_t *label_len)
{
    static const char ext[] = CHIPFMT_NDEF_EXT_TYPE;
    const size_t ext_len = sizeof(ext) - 1u;
    size_t pos = 0;
    unsigned count = 0;
    bool found = false, have_label = false;
    const uint8_t *r = NULL, *lab = NULL;
    size_t rl = 0, ll = 0;
    if (p == NULL || rec == NULL || rec_len == NULL) return CHIPFMT_E_ARG;
    for (;;) {
        uint8_t hdr, tl, il_len = 0;
        size_t pl;
        const uint8_t *type, *payload;
        if (pos >= len) return CHIPFMT_E_NDEF;
        hdr = p[pos++];
        if (count == 0u && (hdr & NDEF_MB) == 0u) return CHIPFMT_E_NDEF;
        if (count != 0u && (hdr & NDEF_MB) != 0u) return CHIPFMT_E_NDEF;
        if ((hdr & NDEF_CF) != 0u) return CHIPFMT_E_NDEF;
        if (pos >= len) return CHIPFMT_E_NDEF;
        tl = p[pos++];
        if ((hdr & NDEF_SR) != 0u) {
            if (pos >= len) return CHIPFMT_E_NDEF;
            pl = p[pos++];
        } else {
            if (len - pos < 4u) return CHIPFMT_E_NDEF;
            pl = ((size_t)p[pos] << 24) | ((size_t)p[pos + 1u] << 16) | ((size_t)p[pos + 2u] << 8) |
                 (size_t)p[pos + 3u];
            pos += 4u;
        }
        if ((hdr & NDEF_IL) != 0u) {
            if (pos >= len) return CHIPFMT_E_NDEF;
            il_len = p[pos++];
        }
        if ((size_t)tl > len - pos) return CHIPFMT_E_NDEF;
        type = p + pos;
        pos += tl;
        if ((size_t)il_len > len - pos) return CHIPFMT_E_NDEF;
        pos += il_len;
        if (pl > len - pos) return CHIPFMT_E_NDEF;
        payload = p + pos;
        pos += pl;
        if (++count > 4u) return CHIPFMT_E_NDEF;
        if ((hdr & 0x07u) == NDEF_TNF_WELL_KNOWN && tl == 1u && type[0] == 'T') {
            if (!have_label && pl >= 1u && (payload[0] & 0x80u) == 0u) {
                size_t lang = (size_t)(payload[0] & 0x3Fu);
                if (1u + lang <= pl) {
                    have_label = true;
                    lab = payload + 1u + lang;
                    ll = pl - 1u - lang;
                }
            }
        } else if ((hdr & 0x07u) == NDEF_TNF_EXTERNAL && tl == ext_len && memcmp(type, ext, ext_len) == 0) {
            if (found) return CHIPFMT_E_NDEF;
            found = true;
            r = payload;
            rl = pl;
        }
        if ((hdr & NDEF_ME) != 0u) break;
    }
    if (pos != len || !found) return CHIPFMT_E_NDEF;
    *rec = r;
    *rec_len = rl;
    if (label) *label = have_label ? lab : NULL;
    if (label_len) *label_len = have_label ? ll : 0u;
    return CHIPFMT_OK;
}

bool chipfmt_label_matches(const chipfmt_chip *c, const uint8_t *label, size_t label_len)
{
    size_t n;
    if (c == NULL || label == NULL || c->name.p == NULL) return false;
    n = c->name.len;
    if (label_len < n || memcmp(label, c->name.p, n) != 0) return false;
    return label_len == n || label[n] == '\n';
}

chipfmt_err_t chipfmt_t2_wrap(const uint8_t *ndef, size_t len, uint8_t *out, size_t cap, size_t *out_len)
{
    size_t n = 0, need;
    if (ndef == NULL || out == NULL || len == 0u || len > 0xFFFEu) return CHIPFMT_E_ARG;
    need = len + (len < 255u ? 3u : 5u);
    if (need > cap) return CHIPFMT_E_NOSPACE;
    out[n++] = 0x03;
    if (len < 255u) {
        out[n++] = (uint8_t)len;
    } else {
        out[n++] = 0xFF;
        out[n++] = (uint8_t)(len >> 8);
        out[n++] = (uint8_t)(len & 0xFFu);
    }
    memcpy(out + n, ndef, len);
    n += len;
    out[n++] = 0xFE;
    if (out_len) *out_len = n;
    return CHIPFMT_OK;
}

chipfmt_err_t chipfmt_t2_unwrap(const uint8_t *mem, size_t len, const uint8_t **ndef, size_t *ndef_len)
{
    size_t pos = 0;
    if (mem == NULL || ndef == NULL || ndef_len == NULL) return CHIPFMT_E_ARG;
    while (pos < len) {
        uint8_t t = mem[pos++];
        size_t l;
        if (t == 0x00u) continue;
        if (t == 0xFEu) return CHIPFMT_E_NDEF;
        if (pos >= len) return CHIPFMT_E_NDEF;
        l = mem[pos++];
        if (l == 0xFFu) {
            if (len - pos < 2u) return CHIPFMT_E_NDEF;
            l = ((size_t)mem[pos] << 8) | (size_t)mem[pos + 1u];
            pos += 2u;
        }
        if (l > len - pos) return CHIPFMT_E_NDEF;
        if (t == 0x03u) {
            if (l == 0u) return CHIPFMT_E_NDEF;
            *ndef = mem + pos;
            *ndef_len = l;
            return CHIPFMT_OK;
        }
        pos += l;
    }
    return CHIPFMT_E_NDEF;
}

const char *chipfmt_tag_name(chipfmt_tag_class c)
{
    switch (c) {
    case CHIPFMT_TAG_NTAG213: return "NTAG213 (Type 2, 144 B)";
    case CHIPFMT_TAG_NTAG215: return "NTAG215 (Type 2, 504 B)";
    case CHIPFMT_TAG_NTAG216: return "NTAG216 (Type 2, 888 B)";
    case CHIPFMT_TAG_T4T_NDEF_FILE: return "Type 4 NDEF file (NTAG 424 DNA class, 256 B)";
    default: return "?";
    }
}

size_t chipfmt_tag_user_bytes(chipfmt_tag_class c)
{
    switch (c) {
    case CHIPFMT_TAG_NTAG213: return 144u;
    case CHIPFMT_TAG_NTAG215: return 504u;
    case CHIPFMT_TAG_NTAG216: return 888u;
    case CHIPFMT_TAG_T4T_NDEF_FILE: return 256u;
    default: return 0u;
    }
}

size_t chipfmt_tag_footprint(chipfmt_tag_class c, size_t ndef_len)
{
    if (c == CHIPFMT_TAG_T4T_NDEF_FILE) return ndef_len + 2u; /* NLEN */
    return ndef_len + (ndef_len < 255u ? 3u : 5u);            /* TLV T, L, terminator */
}

bool chipfmt_tag_fits(chipfmt_tag_class c, size_t ndef_len)
{
    size_t cap = chipfmt_tag_user_bytes(c);
    return cap != 0u && chipfmt_tag_footprint(c, ndef_len) <= cap;
}
