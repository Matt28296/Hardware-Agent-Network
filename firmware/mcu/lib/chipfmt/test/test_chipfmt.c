/*
 * Unit tests for chipfmt (REQ-204, 205, 207, 210, 214, 215, 218).
 * Host build only. Uses vendored Monocypher for real Ed25519, BLAKE2b, X25519 and
 * XChaCha20-Poly1305. Run through firmware/mcu/test-host.sh, which also builds
 * this file with AddressSanitizer and UndefinedBehaviorSanitizer.
 *
 * The keys in this file are TEST ONLY and public. They never sign real chips.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "chipfmt.h"
#include "monocypher-ed25519.h"
#include "monocypher.h"

static int g_pass, g_fail;
#define CHECK(c) \
    do { \
        if (c) g_pass++; \
        else { g_fail++; printf("FAIL %s:%d: %s\n", __FILE__, __LINE__, #c); } \
    } while (0)
#define CHECK_ERR(expr, want) \
    do { \
        chipfmt_err_t e_ = (expr); \
        if (e_ == (want)) g_pass++; \
        else { \
            g_fail++; \
            printf("FAIL %s:%d: %s -> \"%s\", want \"%s\"\n", __FILE__, __LINE__, #expr, \
                   chipfmt_strerror(e_), chipfmt_strerror(want)); \
        } \
    } while (0)

/* ---- test keys and callbacks --------------------------------------------- */

typedef struct {
    uint8_t sk[64], pk[32], id[8];
} tkey;

static void tkey_init(tkey *k, uint8_t seed_byte)
{
    uint8_t seed[32], h[32];
    memset(seed, seed_byte, sizeof seed);
    crypto_ed25519_key_pair(k->sk, k->pk, seed);
    crypto_blake2b(h, 32, k->pk, 32);
    memcpy(k->id, h, 8);
}
static int t_sign(void *ctx, const uint8_t *m, size_t n, uint8_t sig[64])
{
    crypto_ed25519_sign(sig, ((const tkey *)ctx)->sk, m, n);
    return 0;
}
static int t_verify(void *ctx, const uint8_t kid[8], const uint8_t *m, size_t n, const uint8_t sig[64])
{
    const tkey *k = ctx;
    if (memcmp(kid, k->id, 8) != 0) return -1;
    return crypto_ed25519_check(sig, k->pk, m, n) == 0 ? 1 : 0;
}

static tkey KEY_A, KEY_B;
static const uint8_t CHIP_ID[8] = {1, 2, 3, 4, 5, 6, 7, 8};
static const uint8_t UID7[7] = {0x04, 0xA1, 0xB2, 0xC3, 0xD4, 0xE5, 0xF6};

static void hexprint(const char *tag, const uint8_t *p, size_t n)
{
    size_t i;
    printf("%s (%zu bytes): ", tag, n);
    for (i = 0; i < n; i++) printf("%02x", p[i]);
    printf("\n");
}
static void hex2bin(const char *h, uint8_t *out, size_t *n)
{
    size_t i, l = strlen(h) / 2;
    for (i = 0; i < l; i++) {
        unsigned v;
        sscanf(h + 2 * i, "%2x", &v);
        out[i] = (uint8_t)v;
    }
    *n = l;
}

/* ---- canonical chips ------------------------------------------------------ */

static size_t build_tv_chip(uint8_t *buf, size_t cap, bool signed_, bool bound)
{
    chipfmt_builder b;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    size_t n = 0;
    chipfmt_step st[4];
    memset(st, 0, sizeof st);
    st[0].op = CHIPFMT_OP_OPEN_TOOL; st[0].nargs = 1; st[0].arg[0] = CHIPFMT_TOOL_IR;
    st[1].op = CHIPFMT_OP_IR_SEND;   st[1].nargs = 1; st[1].arg[0] = 0;
    st[2].op = CHIPFMT_OP_WAIT;      st[2].nargs = 2; st[2].arg[0] = 0xF4; st[2].arg[1] = 0x01; /* 500 ms */
    st[3].op = CHIPFMT_OP_IR_SEND;   st[3].nargs = 1; st[3].arg[0] = 1;
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_TOOL,
                   (uint8_t)((signed_ ? CHIPFMT_FLAG_SIGNED : 0u) | (bound ? CHIPFMT_FLAG_UID_BOUND : 0u)),
                   CHIP_ID);
    chipfmt_b_name(&b, "Living room TV");
    chipfmt_b_desc(&b, "TV and soundbar on");
    chipfmt_b_caps(&b, CHIPFMT_CAP_IR);
    chipfmt_b_routine(&b, st, 4);
    chipfmt_b_ir(&b, CHIPFMT_IR_NEC, 0x04u, 0x08u, 0);
    chipfmt_b_ir(&b, CHIPFMT_IR_SAMSUNG32, 0x0707u, 0x02u, 0);
    if (signed_)
        CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, bound ? UID7 : NULL,
                                          bound ? sizeof UID7 : 0, scratch, sizeof scratch, &n),
                  CHIPFMT_OK);
    else
        CHECK_ERR(chipfmt_b_finish(&b, &n), CHIPFMT_OK);
    return n;
}

static size_t build_key_chip(uint8_t *buf, size_t cap)
{
    chipfmt_builder b;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    size_t n = 0;
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, CHIP_ID);
    chipfmt_b_name(&b, "Bench key");
    chipfmt_b_keychip(&b, CHIPFMT_KEYMODE_BADUSB | CHIPFMT_KEYMODE_GPIO_POWER, 600, 1);
    CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, UID7, sizeof UID7, scratch,
                                      sizeof scratch, &n), CHIPFMT_OK);
    return n;
}

static size_t build_link_chip(uint8_t *buf, size_t cap)
{
    chipfmt_builder b;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    static const uint8_t fp[8] = {9, 9, 9, 9, 8, 8, 8, 8};
    size_t n = 0;
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_LINK, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, CHIP_ID);
    chipfmt_b_name(&b, "Companion link");
    chipfmt_b_linkchip(&b, fp, 3, 2);
    CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, UID7, sizeof UID7, scratch,
                                      sizeof scratch, &n), CHIPFMT_OK);
    return n;
}

static size_t build_profile_chip(uint8_t *buf, size_t cap)
{
    chipfmt_builder b;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    chipfmt_setting s[3] = {{CHIPFMT_PK_BRIGHTNESS, 60}, {CHIPFMT_PK_VOLUME, 20}, {CHIPFMT_PK_THEME, 3}};
    size_t n = 0;
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_PROFILE, CHIPFMT_FLAG_SIGNED, CHIP_ID);
    chipfmt_b_name(&b, "Night mode");
    chipfmt_b_profile(&b, s, 3);
    CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, NULL, 0, scratch, sizeof scratch, &n),
              CHIPFMT_OK);
    return n;
}

static size_t build_ability_chip(uint8_t *buf, size_t cap, uint16_t id)
{
    chipfmt_builder b;
    size_t n = 0;
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_ABILITY, 0, CHIP_ID);
    chipfmt_b_name(&b, "Sparkle");
    chipfmt_b_ability(&b, id, 0);
    CHECK_ERR(chipfmt_b_finish(&b, &n), CHIPFMT_OK);
    return n;
}

/* Wi-Fi chip with a real sealed secret (container proof only; the construction is a
 * proposal for security-engineer, WP-011). */
static size_t build_wifi_chip(uint8_t *buf, size_t cap, const uint8_t recip_sk[32],
                              const uint8_t recip_id[8], const char *psk)
{
    chipfmt_builder b;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    uint8_t esk[32], epk[32], rpk[32], shared[32], key[32], nonce[24], mac[16], ct[64], ad[9 + 8];
    uint8_t kin[96];
    size_t n = 0, pl = strlen(psk);
    memset(esk, 0x77, 32);
    memset(nonce, 0x11, 24);
    crypto_x25519_public_key(epk, esk);
    crypto_x25519_public_key(rpk, recip_sk);
    crypto_x25519(shared, esk, rpk);
    memcpy(kin, shared, 32);
    memcpy(kin + 32, epk, 32);
    memcpy(kin + 64, rpk, 32);
    crypto_blake2b(key, 32, kin, 96);
    memcpy(ad, "seal-v1:", 8);
    memcpy(ad + 8, CHIP_ID, 8);
    ad[16] = CHIPFMT_SEAL_WIFI_PSK;
    crypto_aead_lock(ct, mac, key, nonce, ad, 17, (const uint8_t *)psk, pl);
    chipfmt_b_init(&b, buf, cap, CHIPFMT_KIND_PROFILE, CHIPFMT_FLAG_SIGNED, CHIP_ID);
    chipfmt_b_name(&b, "Home Wi-Fi");
    {
        chipfmt_setting s = {CHIPFMT_PK_BRIGHTNESS, 50};
        chipfmt_b_profile(&b, &s, 1);
    }
    chipfmt_b_wifi(&b, 1, "HomeNet");
    chipfmt_b_sealed(&b, CHIPFMT_SEAL_WIFI_PSK, recip_id, epk, nonce, mac, ct, pl);
    CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, NULL, 0, scratch, sizeof scratch, &n),
              CHIPFMT_OK);
    return n;
}

/* Golden vector: set after the first run (see the PRINT line below). */
static const char GOLDEN_TV_HEX[] = "43460100010152000102030405060708010e4c6976696e6720726f6f6d2054560212545620616e6420736f756e64626172206f6e030401000000050e040101010301000202f401030101080a01040000000800000000080a030707000002000000000126e88ab5574ac2e8b3a96cc5fcb65c72df960fc0404e0302580cfdcf585fdfac7961db5fb6b16cfc56a09b1f4035a2e28fe3fabac435db266451ce597388beee029fb1635e46e807";

/* ---- span invariant: no pointer escapes the record ------------------------ */

static bool in_buf(const uint8_t *base, size_t len, const uint8_t *p, size_t n)
{
    if (n == 0) return true;
    return p != NULL && p >= base && n <= len && (size_t)(p - base) <= len - n;
}
static bool spans_ok(const uint8_t *rec, size_t len, const chipfmt_chip *c)
{
    size_t i;
    bool ok = in_buf(rec, len, c->name.p, c->name.len) && in_buf(rec, len, c->desc.p, c->desc.len) &&
              in_buf(rec, len, c->contact.p, c->contact.len) && in_buf(rec, len, c->note.p, c->note.len) &&
              in_buf(rec, len, c->tool_preset.p, c->tool_preset.len) &&
              in_buf(rec, len, c->wifi_ssid.p, c->wifi_ssid.len) &&
              in_buf(rec, len, c->signed_ptr, c->signed_len);
    for (i = 0; i < c->n_ir; i++) ok = ok && in_buf(rec, len, c->ir[i].raw, 2u * c->ir[i].n_raw);
    for (i = 0; i < c->n_signals; i++) ok = ok && in_buf(rec, len, c->signals[i].body, c->signals[i].len);
    for (i = 0; i < c->n_sealed; i++) ok = ok && in_buf(rec, len, c->sealed[i].ct, c->sealed[i].ct_len);
    return ok;
}

/* ---- raw record helper for negative tests -------------------------------- */

typedef struct {
    uint8_t b[1100];
    size_t n;
} body_t;
static void bf(body_t *x, uint8_t id, const void *v, size_t l)
{
    x->b[x->n++] = id;
    x->b[x->n++] = (uint8_t)l;
    if (l) memcpy(x->b + x->n, v, l);
    x->n += l;
}
static void bfs(body_t *x, uint8_t id, const char *s) { bf(x, id, s, strlen(s)); }

static size_t raw_rec(uint8_t *out, uint8_t kind, uint8_t flags, const body_t *body)
{
    size_t n = 16;
    out[0] = 'C'; out[1] = 'F'; out[2] = 1; out[3] = 0; out[4] = kind; out[5] = flags;
    out[6] = (uint8_t)(body->n & 0xFF); out[7] = (uint8_t)(body->n >> 8);
    memcpy(out + 8, CHIP_ID, 8);
    memcpy(out + 16, body->b, body->n);
    n += body->n;
    if (flags & CHIPFMT_FLAG_SIGNED) {
        out[n++] = 1; /* alg */
        memset(out + n, 0xAB, 8 + 64);
        n += 72;
    }
    return n;
}

static chipfmt_err_t try_body(uint8_t kind, uint8_t flags, const body_t *body)
{
    uint8_t rec[1200];
    chipfmt_chip c;
    size_t n = raw_rec(rec, kind, flags, body);
    return chipfmt_parse(rec, n, &c);
}

static void base_tool(body_t *x)
{
    uint8_t t = 1;
    x->n = 0;
    bfs(x, CHIPFMT_F_NAME, "T");
    bf(x, CHIPFMT_F_TOOL, &t, 1);
}

static void test_negatives(void)
{
    body_t x;
    uint8_t one = 1, v[300];
    size_t i;

    base_tool(&x);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_OK);

    x.n = 0; { uint8_t t = 1; bf(&x, CHIPFMT_F_TOOL, &t, 1); }
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_MISSING); /* no name */
    x.n = 0; bf(&x, CHIPFMT_F_NAME, "", 0); bf(&x, CHIPFMT_F_TOOL, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE);
    x.n = 0; bfs(&x, CHIPFMT_F_NAME, "0123456789012345678901234"); bf(&x, CHIPFMT_F_TOOL, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); /* 25 bytes */
    x.n = 0; bfs(&x, CHIPFMT_F_NAME, " T"); bf(&x, CHIPFMT_F_TOOL, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_UTF8);
    {
        static const char *bad[] = {"\xC0\x80", "\xED\xA0\x80", "\xE2\x80\xAE", "A\x07", "A\x7F", "\xF4\x90\x80\x80",
                                    "\xC2\x85", "\xE2\x80\x8B", "\xEF\xBB\xBF", "\xE0\x80\x80", "A\xC3", "\xFF"};
        for (i = 0; i < sizeof bad / sizeof bad[0]; i++) {
            x.n = 0; bfs(&x, CHIPFMT_F_NAME, bad[i]); bf(&x, CHIPFMT_F_TOOL, &one, 1);
            CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_UTF8);
        }
        x.n = 0; bf(&x, CHIPFMT_F_NAME, "A\0B", 3); bf(&x, CHIPFMT_F_TOOL, &one, 1);
        CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_UTF8); /* NUL */
        x.n = 0; bfs(&x, CHIPFMT_F_NAME, "Caf\xC3\xA9 \xF0\x9F\x93\xBA"); bf(&x, CHIPFMT_F_TOOL, &one, 1);
        CHECK_ERR(try_body(1, 0, &x), CHIPFMT_OK); /* valid multi-byte text */
    }
    base_tool(&x); bfs(&x, CHIPFMT_F_NAME, "U");
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_DUP);
    base_tool(&x); bf(&x, 0x7F, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_CRITICAL);
    base_tool(&x); bf(&x, 0x11, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_CRITICAL); /* first unassigned critical id */
    base_tool(&x); bf(&x, 0x90, "xyz", 3);
    {
        uint8_t rec[300]; chipfmt_chip c;
        size_t n = raw_rec(rec, 1, 0, &x);
        CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
        CHECK(c.n_ignored == 1);
    }
    base_tool(&x); bf(&x, 0, &one, 1);
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD);
    base_tool(&x); x.b[x.n++] = CHIPFMT_F_NOTE; x.b[x.n++] = 50; /* overruns the body */
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD);
    base_tool(&x); x.b[x.n++] = CHIPFMT_F_NOTE; /* one stray byte */
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD);
    { uint8_t t0 = 0, t10 = 10;
      x.n = 0; bfs(&x, 1, "T"); bf(&x, CHIPFMT_F_TOOL, &t0, 1); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE);
      x.n = 0; bfs(&x, 1, "T"); bf(&x, CHIPFMT_F_TOOL, &t10, 1); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    base_tool(&x); { uint8_t r[] = {1, CHIPFMT_OP_JOIN_WIFI, 0}; bf(&x, CHIPFMT_F_ROUTINE, r, 3); }
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_NOT_ALLOWED); /* tool and routine together */
    x.n = 0; bfs(&x, 1, "T");
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_MISSING);
    base_tool(&x); { uint8_t a[4] = {0}; bf(&x, CHIPFMT_F_ABILITY, a, 4); }
    CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_NOT_ALLOWED);

    /* routines */
    {
        struct { const char *what; uint8_t r[80]; size_t l; chipfmt_err_t want; bool wifi; } t[] = {
            {"zero steps", {0}, 1, CHIPFMT_E_STEPS, false},
            {"17 steps", {17}, 1, CHIPFMT_E_STEPS, false},
            {"unknown op 0x7E", {1, 0x7E, 0}, 3, CHIPFMT_E_OPCODE, false},
            {"op 0x80 forbidden", {1, 0x80, 0}, 3, CHIPFMT_E_FORBIDDEN, false},
            {"op 0xFF forbidden", {1, 0xFF, 0}, 3, CHIPFMT_E_FORBIDDEN, false},
            {"op 0x00", {1, 0x00, 0}, 3, CHIPFMT_E_OPCODE, false},
            {"WAIT with 1 arg", {1, CHIPFMT_OP_WAIT, 1, 5}, 4, CHIPFMT_E_RANGE, false},
            {"IR_SEND no IR data", {1, CHIPFMT_OP_IR_SEND, 1, 0}, 4, CHIPFMT_E_INDEX, false},
            {"SIGNAL_SEND no data", {1, CHIPFMT_OP_SIGNAL_SEND, 1, 0}, 4, CHIPFMT_E_INDEX, false},
            {"BADUSB no ref", {1, CHIPFMT_OP_BADUSB_RUN, 1, 0}, 4, CHIPFMT_E_INDEX, false},
            {"WAIT 0 ms", {1, CHIPFMT_OP_WAIT, 2, 0, 0}, 5, CHIPFMT_E_RANGE, false},
            {"WAIT 30001 ms", {1, CHIPFMT_OP_WAIT, 2, 0x31, 0x75}, 5, CHIPFMT_E_RANGE, false},
            {"UART 100 baud", {1, CHIPFMT_OP_UART_CONSOLE, 4, 100, 0, 0, 0}, 7, CHIPFMT_E_RANGE, false},
            {"JOIN_WIFI no wifi", {1, CHIPFMT_OP_JOIN_WIFI, 0}, 3, CHIPFMT_E_INDEX, false},
            {"LOGIC mask 0", {1, CHIPFMT_OP_LOGIC_ARM, 3, 0, 1, 0}, 6, CHIPFMT_E_RANGE, false},
            {"GPIO rail 3", {1, CHIPFMT_OP_GPIO_POWER, 2, 3, 1}, 5, CHIPFMT_E_RANGE, false},
            {"trailing byte", {1, CHIPFMT_OP_JOIN_WIFI, 0, 0}, 4, CHIPFMT_E_STEPS, true},
            {"arg count 5", {1, CHIPFMT_OP_WAIT, 5, 1, 2, 3, 4, 5}, 8, CHIPFMT_E_STEPS, false},
            {"truncated step", {2, CHIPFMT_OP_JOIN_WIFI, 0}, 3, CHIPFMT_E_STEPS, true},
        };
        for (i = 0; i < sizeof t / sizeof t[0]; i++) {
            x.n = 0; bfs(&x, 1, "T"); bf(&x, CHIPFMT_F_ROUTINE, t[i].r, t[i].l);
            if (t[i].wifi) { uint8_t w[] = {0, 1, 'W'}; bf(&x, CHIPFMT_F_WIFI, w, 3); }
            {
                chipfmt_err_t e = try_body(1, 0, &x);
                if (e == t[i].want) g_pass++;
                else { g_fail++; printf("FAIL routine '%s': got \"%s\" want \"%s\"\n", t[i].what, chipfmt_strerror(e), chipfmt_strerror(t[i].want)); }
            }
        }
        { uint8_t r[1 + 17 * 2]; r[0] = 16; for (i = 0; i < 16; i++) { r[1 + 2 * i] = CHIPFMT_OP_JOIN_WIFI; r[2 + 2 * i] = 0; }
          { uint8_t w[] = {0, 1, 'W'}; x.n = 0; bfs(&x, 1, "T"); bf(&x, CHIPFMT_F_ROUTINE, r, 33); bf(&x, CHIPFMT_F_WIFI, w, 3);
            CHECK_ERR(try_body(1, 0, &x), CHIPFMT_OK); } /* exactly 16 steps */ }
    }

    /* profile: only keys 1..7 exist; 0xF0..0xFF are forbidden, never assignable (REQ-210) */
    for (i = 0; i < 256; i++) {
        uint8_t p[3] = {(uint8_t)i, 1, 0};
        chipfmt_err_t e;
        x.n = 0; bfs(&x, 1, "P"); bf(&x, CHIPFMT_F_PROFILE, p, 3);
        e = try_body(CHIPFMT_KIND_PROFILE, 0, &x);
        if (i >= 1 && i <= 7) CHECK(e == CHIPFMT_OK);
        else if (i >= 0xF0) CHECK(e == CHIPFMT_E_FORBIDDEN);
        else CHECK(e == CHIPFMT_E_RANGE);
    }
    { uint8_t p[6] = {1, 5, 0, 1, 6, 0}; x.n = 0; bfs(&x, 1, "P"); bf(&x, CHIPFMT_F_PROFILE, p, 6);
      CHECK_ERR(try_body(2, 0, &x), CHIPFMT_E_FIELD_DUP); }
    { uint8_t p[3] = {1, 101, 0}; x.n = 0; bfs(&x, 1, "P"); bf(&x, CHIPFMT_F_PROFILE, p, 3);
      CHECK_ERR(try_body(2, 0, &x), CHIPFMT_E_RANGE); }

    /* data fields */
    { uint8_t ir[10] = {0, 0}; base_tool(&x); bf(&x, CHIPFMT_F_IR, ir, 10); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { uint8_t ir[10] = {1, 4, 0, 0, 0, 8, 0, 0, 0, 11}; base_tool(&x); bf(&x, CHIPFMT_F_IR, ir, 10); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { uint8_t ir[3 + 6] = {0x7F, 38, 3, 1, 0, 1, 0, 1, 0}; base_tool(&x); bf(&x, CHIPFMT_F_IR, ir, 9); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* odd n */
    { uint8_t ir[3 + 4] = {0x7F, 38, 2, 1, 0, 0, 0}; base_tool(&x); bf(&x, CHIPFMT_F_IR, ir, 7); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* zero duration */
    { uint8_t ir[3 + 4] = {0x7F, 38, 2, 1, 0, 2, 0}; base_tool(&x); bf(&x, CHIPFMT_F_IR, ir, 7); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_OK); }
    base_tool(&x); { uint8_t ir[10] = {1, 4, 0, 0, 0, 8, 0, 0, 0, 0}; for (i = 0; i < 9; i++) bf(&x, CHIPFMT_F_IR, ir, 10); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_DUP); }
    { uint8_t s[1] = {0}; base_tool(&x); bf(&x, CHIPFMT_F_SIGNAL, s, 1); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { uint8_t s[2] = {0, 5}; base_tool(&x); bf(&x, CHIPFMT_F_SIGNAL, s, 2); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* class 0 */
    { uint8_t s[2] = {1, 5}; base_tool(&x); bf(&x, CHIPFMT_F_SIGNAL, s, 2); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_OK); }
    { uint8_t w[] = {1, 1, 'W'}; base_tool(&x); bf(&x, CHIPFMT_F_WIFI, w, 3); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_FIELD_MISSING); } /* secured, no sealed PSK */
    { uint8_t w[] = {1, 5, 'W'}; base_tool(&x); bf(&x, CHIPFMT_F_WIFI, w, 3); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { uint8_t w[] = {3, 1, 'W'}; base_tool(&x); bf(&x, CHIPFMT_F_WIFI, w, 3); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { memset(v, 0, sizeof v); v[0] = 2; base_tool(&x); bf(&x, CHIPFMT_F_REF, v, 37); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* kind 2 */
    { memset(v, 0, sizeof v); v[0] = 1; base_tool(&x); bf(&x, CHIPFMT_F_REF, v, 37); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* size 0 */
    { memset(v, 0, sizeof v); v[0] = 1; v[4] = 2; /* size 0x02000000 > 16 MiB */ base_tool(&x); bf(&x, CHIPFMT_F_REF, v, 37); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { memset(v, 1, sizeof v); v[0] = 1; base_tool(&x); bf(&x, CHIPFMT_F_SEALED, v, 81); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* no ciphertext */
    { memset(v, 1, sizeof v); v[0] = 1; base_tool(&x); bf(&x, CHIPFMT_F_SEALED, v, 81 + 97); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); }
    { memset(v, 1, sizeof v); v[0] = 4; base_tool(&x); bf(&x, CHIPFMT_F_SEALED, v, 90); CHECK_ERR(try_body(1, 0, &x), CHIPFMT_E_RANGE); } /* purpose 4 */

    /* key and link chip invariants */
    { uint8_t k[5] = {1, 0x58, 0x02, 1, 0};
      x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, 0, &x), CHIPFMT_E_SIG_REQUIRED);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED, &x), CHIPFMT_E_UID_REQUIRED);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_OK);
      k[0] = 0; x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE);
      k[0] = 8; x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE);
      k[0] = 1; k[1] = 0x11; k[2] = 0x0E; /* 3601 s */ x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE);
      k[1] = 0; k[2] = 0; k[3] = 5; x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE);
      k[3] = 1; k[4] = 1; x.n = 0; bfs(&x, 1, "K"); bf(&x, CHIPFMT_F_KEYCHIP, k, 5);
      CHECK_ERR(try_body(CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE); }
    { uint8_t l[10] = {1, 2, 3, 4, 5, 6, 7, 8, 2, 1};
      x.n = 0; bfs(&x, 1, "L"); bf(&x, CHIPFMT_F_LINKCHIP, l, 10);
      CHECK_ERR(try_body(CHIPFMT_KIND_LINK, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_RANGE); /* secure file must be 3 */
      l[8] = 3; x.n = 0; bfs(&x, 1, "L"); bf(&x, CHIPFMT_F_LINKCHIP, l, 10);
      CHECK_ERR(try_body(CHIPFMT_KIND_LINK, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_OK);
      CHECK_ERR(try_body(CHIPFMT_KIND_LINK, CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_SIG_REQUIRED); }
    { base_tool(&x); CHECK_ERR(try_body(CHIPFMT_KIND_TOOL, CHIPFMT_FLAG_UID_BOUND, &x), CHIPFMT_E_SIG_REQUIRED); }

    /* header-level */
    {
        uint8_t rec[300], good[300]; chipfmt_chip c; size_t n;
        base_tool(&x); n = raw_rec(good, 1, 0, &x);
        memcpy(rec, good, n); rec[0] = 'X'; CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_E_MAGIC);
        memcpy(rec, good, n); rec[2] = 2; CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_E_VERSION);
        memcpy(rec, good, n); rec[3] = 9; CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK); /* newer minor accepted */
        CHECK(c.ver_minor == 9);
        memcpy(rec, good, n); rec[4] = 0; CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_E_KIND);
        memcpy(rec, good, n); rec[4] = 6; CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_E_KIND);
        for (i = 2; i < 8; i++) { memcpy(rec, good, n); rec[5] = (uint8_t)(1u << i); CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_E_FLAGS); }
        memcpy(rec, good, n); rec[n] = 0; CHECK_ERR(chipfmt_parse(rec, n + 1, &c), CHIPFMT_E_LENGTH);
        CHECK_ERR(chipfmt_parse(good, n - 1, &c), CHIPFMT_E_TRUNCATED);
        CHECK_ERR(chipfmt_parse(good, 15, &c), CHIPFMT_E_TRUNCATED);
        CHECK_ERR(chipfmt_parse(good, 0, &c), CHIPFMT_E_TRUNCATED);
        CHECK_ERR(chipfmt_parse(NULL, 0, &c), CHIPFMT_E_ARG);
        CHECK_ERR(chipfmt_parse(good, n, NULL), CHIPFMT_E_ARG);
        { static uint8_t big[CHIPFMT_MAX_RECORD + 1]; memset(big, 0, sizeof big); CHECK_ERR(chipfmt_parse(big, sizeof big, &c), CHIPFMT_E_SIZE); }
        /* signature algorithm */
        { body_t y; uint8_t r2[300]; size_t m; base_tool(&y); m = raw_rec(r2, 1, CHIPFMT_FLAG_SIGNED, &y);
          CHECK_ERR(chipfmt_parse(r2, m, &c), CHIPFMT_OK); r2[m - 73] = 2; CHECK_ERR(chipfmt_parse(r2, m, &c), CHIPFMT_E_SIG_ALG); }
    }
}

/* ---- positive tests ------------------------------------------------------- */

static void test_roundtrip_and_trust(void)
{
    uint8_t rec[CHIPFMT_MAX_RECORD], scratch[CHIPFMT_SIGN_INPUT_MAX];
    chipfmt_chip c;
    size_t n;
    uint32_t f;

    /* tool chip, signed by the trusted key */
    n = build_tv_chip(rec, sizeof rec, true, false);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(c.kind == CHIPFMT_KIND_TOOL && c.n_steps == 4 && c.n_ir == 2 && c.has_sig);
    CHECK(c.name.len == 14 && memcmp(c.name.p, "Living room TV", 14) == 0);
    CHECK(c.steps[1].needs_gate && c.steps[3].needs_gate && !c.steps[0].needs_gate && !c.steps[2].needs_gate);
    CHECK(c.ir[0].proto == CHIPFMT_IR_NEC && c.ir[0].addr == 4 && c.ir[0].cmd == 8);
    CHECK(c.ir[1].proto == CHIPFMT_IR_SAMSUNG32 && c.ir[1].addr == 0x0707);
    CHECK(chipfmt_required_caps(&c) == CHIPFMT_CAP_IR);
    CHECK(spans_ok(rec, n, &c));
    CHECK(chipfmt_verify(&c, NULL, 0, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_OWNER);
    f = chipfmt_features(&c, CHIPFMT_TRUST_OWNER);
    CHECK((f & CHIPFMT_USE_ROUTINE) && (f & CHIPFMT_USE_DATA_OWNER) && (f & CHIPFMT_USE_DISPLAY));
    /* wrong key: signed by someone this device does not trust */
    CHECK(chipfmt_verify(&c, NULL, 0, t_verify, &KEY_B, scratch, sizeof scratch) == CHIPFMT_TRUST_UNKNOWN_KEY);
    f = chipfmt_features(&c, CHIPFMT_TRUST_UNKNOWN_KEY);
    CHECK(!(f & CHIPFMT_USE_ROUTINE) && !(f & CHIPFMT_USE_DATA_OWNER) && (f & CHIPFMT_USE_IMPORT_UNTRUSTED) &&
          (f & CHIPFMT_USE_DISPLAY));
    CHECK(chipfmt_verify(&c, NULL, 0, NULL, NULL, scratch, sizeof scratch) == CHIPFMT_TRUST_BAD_SIGNATURE);

    /* UID binding */
    n = build_tv_chip(rec, sizeof rec, true, true);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(chipfmt_verify(&c, UID7, sizeof UID7, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_OWNER);
    { uint8_t other[7] = {1, 2, 3, 4, 5, 6, 7};
      CHECK(chipfmt_verify(&c, other, 7, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_BAD_SIGNATURE); /* copied to another tag */
      CHECK(chipfmt_verify(&c, NULL, 0, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_BAD_SIGNATURE); }

    /* unsigned: restricted mode (REQ-207) */
    n = build_tv_chip(rec, sizeof rec, false, false);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(chipfmt_verify(&c, NULL, 0, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_UNSIGNED);
    f = chipfmt_features(&c, CHIPFMT_TRUST_UNSIGNED);
    CHECK(f == (CHIPFMT_USE_DISPLAY | CHIPFMT_USE_IMPORT_UNTRUSTED));

    /* key and link chips: nothing usable unless owner-signed */
    n = build_key_chip(rec, sizeof rec);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(c.has_keychip && c.key_modes == 3 && c.key_window_s == 600 && c.key_auth_slot == 1);
    CHECK(chipfmt_verify(&c, UID7, 7, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_OWNER);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_OWNER) & CHIPFMT_USE_KEYCHIP) != 0);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_UNKNOWN_KEY) & CHIPFMT_USE_KEYCHIP) == 0);
    n = build_link_chip(rec, sizeof rec);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(c.has_linkchip && c.link_secure_file == 3 && c.link_auth_slot == 2);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_OWNER) & CHIPFMT_USE_LINK) != 0);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_BAD_SIGNATURE) & CHIPFMT_USE_LINK) == 0);

    /* profile and ability */
    n = build_profile_chip(rec, sizeof rec);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(c.n_settings == 3 && c.settings[1].key == CHIPFMT_PK_VOLUME && c.settings[1].value == 20);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_OWNER) & CHIPFMT_USE_PROFILE) != 0);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_UNSIGNED) & CHIPFMT_USE_PROFILE) == 0);
    n = build_ability_chip(rec, sizeof rec, 0x0012);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_UNSIGNED) & CHIPFMT_USE_ABILITY_COSMETIC) != 0);
    n = build_ability_chip(rec, sizeof rec, 0x8002);
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_UNSIGNED) & (CHIPFMT_USE_ABILITY_COSMETIC | CHIPFMT_USE_ABILITY_SKILL)) == 0);
    CHECK((chipfmt_features(&c, CHIPFMT_TRUST_OWNER) & CHIPFMT_USE_ABILITY_SKILL) != 0);

    /* encoder refuses to emit an invalid record */
    { chipfmt_builder b; chipfmt_b_init(&b, rec, sizeof rec, CHIPFMT_KIND_TOOL, 0, CHIP_ID);
      chipfmt_b_name(&b, "0123456789012345678901234"); chipfmt_b_tool(&b, 1, NULL);
      CHECK_ERR(chipfmt_b_finish(&b, &n), CHIPFMT_E_RANGE); }
    { chipfmt_builder b; uint8_t tiny[20]; chipfmt_b_init(&b, tiny, sizeof tiny, CHIPFMT_KIND_TOOL, 0, CHIP_ID);
      chipfmt_b_name(&b, "A long name here"); CHECK_ERR(chipfmt_b_finish(&b, &n), CHIPFMT_E_NOSPACE); }
    { chipfmt_builder b; chipfmt_b_init(&b, rec, sizeof rec, CHIPFMT_KIND_KEY, CHIPFMT_FLAG_SIGNED | CHIPFMT_FLAG_UID_BOUND, CHIP_ID);
      chipfmt_b_name(&b, "K"); chipfmt_b_keychip(&b, 1, 0, 0);
      CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, NULL, 0, scratch, sizeof scratch, &n), CHIPFMT_E_ARG); } /* bound but no UID */
}

static void test_wifi_sealed(void)
{
    uint8_t rec[CHIPFMT_MAX_RECORD], rsk[32], rpk[32], rid[8], h[32];
    chipfmt_chip c;
    size_t n;
    memset(rsk, 0x55, 32);
    crypto_x25519_public_key(rpk, rsk);
    crypto_blake2b(h, 32, rpk, 32);
    memcpy(rid, h, 8);
    n = build_wifi_chip(rec, sizeof rec, rsk, rid, "correct horse battery");
    CHECK_ERR(chipfmt_parse(rec, n, &c), CHIPFMT_OK);
    CHECK(c.has_wifi && c.wifi_security == 1 && c.wifi_ssid.len == 7 && c.n_sealed == 1);
    CHECK(memcmp(c.sealed[0].recipient_key_id, rid, 8) == 0 && c.sealed[0].ct_len == 21);
    /* the plaintext password never appears in the record */
    { size_t i, hit = 0; for (i = 0; i + 7 <= n; i++) if (memcmp(rec + i, "correct", 7) == 0) hit++; CHECK(hit == 0); }
    /* recipient can unseal; the chip's AD binds purpose and chip id */
    {
        uint8_t shared[32], key[32], kin[96], ad[17], pt[64];
        crypto_x25519(shared, rsk, c.sealed[0].eph_pk);
        memcpy(kin, shared, 32); memcpy(kin + 32, c.sealed[0].eph_pk, 32); memcpy(kin + 64, rpk, 32);
        crypto_blake2b(key, 32, kin, 96);
        memcpy(ad, "seal-v1:", 8); memcpy(ad + 8, c.chip_id, 8); ad[16] = c.sealed[0].purpose;
        CHECK(crypto_aead_unlock(pt, c.sealed[0].mac, key, c.sealed[0].nonce, ad, 17, c.sealed[0].ct, c.sealed[0].ct_len) == 0);
        CHECK(memcmp(pt, "correct horse battery", 21) == 0);
        ad[8] ^= 1; /* chip id changed: sealed blob moved to another chip */
        CHECK(crypto_aead_unlock(pt, c.sealed[0].mac, key, c.sealed[0].nonce, ad, 17, c.sealed[0].ct, c.sealed[0].ct_len) != 0);
    }
}

static void test_gate_table_and_forbidden(void)
{
    unsigned op, valid = 0;
    for (op = 0; op < 256; op++) {
        chipfmt_op_info i = chipfmt_op_lookup((uint8_t)op);
        if (i.valid) valid++;
        if (op >= 0x80) CHECK(!i.valid);
    }
    CHECK(valid == 10);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_IR_SEND).needs_gate);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_SIGNAL_SEND).needs_gate);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_NFC_EMULATE).needs_gate);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_BADUSB_RUN).needs_gate);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_GPIO_POWER).needs_gate);
    CHECK(chipfmt_op_lookup(CHIPFMT_OP_JOIN_WIFI).needs_gate);
    CHECK(!chipfmt_op_lookup(CHIPFMT_OP_OPEN_TOOL).needs_gate && !chipfmt_op_lookup(CHIPFMT_OP_WAIT).needs_gate);
    /* No step can write, change region, limits, security, cloud or debug: those ops do not exist. */
}

/* ---- NDEF and tag classes ------------------------------------------------- */

static void test_ndef(void)
{
    uint8_t rec[CHIPFMT_MAX_RECORD], ndef[1100], mem[1200];
    const uint8_t *r, *lab, *nd;
    size_t n, nn, rl, ll, ml, ndl;
    chipfmt_chip c;
    int k;

    n = build_tv_chip(rec, sizeof rec, true, false);
    CHECK_ERR(chipfmt_ndef_build(rec, n, "Living room TV\nTV and soundbar on", ndef, sizeof ndef, &nn), CHIPFMT_OK);
    CHECK_ERR(chipfmt_ndef_extract(ndef, nn, &r, &rl, &lab, &ll), CHIPFMT_OK);
    CHECK(rl == n && memcmp(r, rec, n) == 0 && ll == 33 && lab != NULL);
    CHECK_ERR(chipfmt_parse(r, rl, &c), CHIPFMT_OK);
    CHECK(chipfmt_label_matches(&c, lab, ll));
    CHECK(!chipfmt_label_matches(&c, (const uint8_t *)"Other", 5));
    CHECK(!chipfmt_label_matches(&c, (const uint8_t *)"Living room TVX", 15));
    CHECK_ERR(chipfmt_t2_wrap(ndef, nn, mem, sizeof mem, &ml), CHIPFMT_OK);
    CHECK_ERR(chipfmt_t2_unwrap(mem, ml, &nd, &ndl), CHIPFMT_OK);
    CHECK(ndl == nn && memcmp(nd, ndef, nn) == 0);
    CHECK(ml == chipfmt_tag_footprint(CHIPFMT_TAG_NTAG215, nn));

    /* sizes, REQ-208 */
    printf("size: signed TV chip: record %zu B, NDEF %zu B (label 33 B text), Type 2 memory %zu B\n", n, nn, ml);
    CHECK(!chipfmt_tag_fits(CHIPFMT_TAG_NTAG213, nn));
    CHECK(chipfmt_tag_fits(CHIPFMT_TAG_NTAG215, nn));
    CHECK(chipfmt_tag_fits(CHIPFMT_TAG_NTAG216, nn));
    CHECK(chipfmt_tag_fits(CHIPFMT_TAG_T4T_NDEF_FILE, nn));
    {
        size_t un = build_tv_chip(rec, sizeof rec, false, false), un2;
        CHECK_ERR(chipfmt_ndef_build(rec, un, "Living room TV", ndef, sizeof ndef, &un2), CHIPFMT_OK);
        printf("size: unsigned TV chip, name-only label: record %zu B, NDEF %zu B, footprint %zu B\n", un, un2,
               chipfmt_tag_footprint(CHIPFMT_TAG_NTAG213, un2));
        CHECK(chipfmt_tag_fits(CHIPFMT_TAG_NTAG213, un2));
    }
    /* key chip in the 256-byte Type 4 NDEF file with a name-only label */
    {
        size_t kn = build_key_chip(rec, sizeof rec), k2;
        CHECK_ERR(chipfmt_ndef_build(rec, kn, "Bench key", ndef, sizeof ndef, &k2), CHIPFMT_OK);
        printf("size: signed key chip: record %zu B, NDEF %zu B, Type 4 file use %zu of 256 B\n", kn, k2,
               chipfmt_tag_footprint(CHIPFMT_TAG_T4T_NDEF_FILE, k2));
        CHECK(chipfmt_tag_fits(CHIPFMT_TAG_T4T_NDEF_FILE, k2));
    }

    /* large message: 0xFF length form and non-short NDEF record */
    {
        chipfmt_builder b; uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX]; uint8_t raw[100]; uint16_t d[100];
        chipfmt_step st[16]; size_t big, i;
        memset(st, 0, sizeof st);
        for (i = 0; i < 16; i++) { st[i].op = CHIPFMT_OP_IR_SEND; st[i].nargs = 1; st[i].arg[0] = (uint8_t)(i % 6); }
        for (i = 0; i < 100; i++) { d[i] = (uint16_t)(50 + i); raw[i] = 0; }
        chipfmt_b_init(&b, rec, sizeof rec, CHIPFMT_KIND_TOOL, CHIPFMT_FLAG_SIGNED, CHIP_ID);
        chipfmt_b_name(&b, "Everything");
        chipfmt_b_desc(&b, "0123456789012345678901234567890123456789012345678901234567890123456789012345678");
        chipfmt_b_routine(&b, st, 16);
        for (i = 0; i < 2; i++) chipfmt_b_ir_raw(&b, 38, d, 100);
        for (i = 0; i < 4; i++) chipfmt_b_ir(&b, CHIPFMT_IR_NEC, (uint32_t)i, 1, 0);
        CHECK_ERR(chipfmt_b_finish_signed(&b, KEY_A.id, t_sign, &KEY_A, NULL, 0, scratch, sizeof scratch, &big), CHIPFMT_OK);
        CHECK_ERR(chipfmt_ndef_build(rec, big, "Everything", ndef, sizeof ndef, &nn), CHIPFMT_OK);
        CHECK(big > 255);
        CHECK_ERR(chipfmt_ndef_extract(ndef, nn, &r, &rl, &lab, &ll), CHIPFMT_OK);
        CHECK(rl == big);
        CHECK_ERR(chipfmt_t2_wrap(ndef, nn, mem, sizeof mem, &ml), CHIPFMT_OK);
        CHECK(mem[1] == 0xFF || nn < 255);
        CHECK_ERR(chipfmt_t2_unwrap(mem, ml, &nd, &ndl), CHIPFMT_OK);
        printf("size: heaviest signed tool chip (16 steps, 2 raw IR of 100 durations, 4 coded IR): record %zu B, NDEF %zu B; NTAG215 %s, NTAG216 %s\n",
               big, nn, chipfmt_tag_fits(CHIPFMT_TAG_NTAG215, nn) ? "fits" : "does not fit",
               chipfmt_tag_fits(CHIPFMT_TAG_NTAG216, nn) ? "fits" : "does not fit");
        (void)raw;
    }

    /* malformed NDEF and Type 2 */
    n = build_tv_chip(rec, sizeof rec, false, false);
    CHECK_ERR(chipfmt_ndef_build(rec, n, "T", ndef, sizeof ndef, &nn), CHIPFMT_OK);
    for (k = 0; k < (int)nn; k++) CHECK(chipfmt_ndef_extract(ndef, (size_t)k, &r, &rl, NULL, NULL) != CHIPFMT_OK); /* every truncation fails */
    { uint8_t m2[1100]; memcpy(m2, ndef, nn); m2[nn] = 0; CHECK_ERR(chipfmt_ndef_extract(m2, nn + 1, &r, &rl, NULL, NULL), CHIPFMT_E_NDEF); }
    { uint8_t m2[1100]; memcpy(m2, ndef, nn); m2[0] &= (uint8_t)~0x80; CHECK_ERR(chipfmt_ndef_extract(m2, nn, &r, &rl, NULL, NULL), CHIPFMT_E_NDEF); } /* no MB */
    { uint8_t m2[1100]; memcpy(m2, ndef, nn); m2[0] |= 0x20; CHECK_ERR(chipfmt_ndef_extract(m2, nn, &r, &rl, NULL, NULL), CHIPFMT_E_NDEF); } /* chunked */
    { uint8_t m2[1100]; memcpy(m2, ndef, nn); m2[0] |= 0x40; CHECK(chipfmt_ndef_extract(m2, nn, &r, &rl, NULL, NULL) != CHIPFMT_OK); } /* early ME */
    { uint8_t m2[1100]; size_t i; memcpy(m2, ndef, nn); for (i = 0; i + 13 <= nn; i++) if (memcmp(m2 + i, "ch.invalid:r1", 13) == 0) { m2[i + 12] = '2'; break; }
      CHECK_ERR(chipfmt_ndef_extract(m2, nn, &r, &rl, NULL, NULL), CHIPFMT_E_NDEF); } /* other type: no chip record */
    { uint8_t two[1100]; size_t half = nn; /* two chip records */
      CHECK_ERR(chipfmt_ndef_build(rec, n, NULL, two, sizeof two, &half), CHIPFMT_OK);
      two[0] &= (uint8_t)~0x40; memcpy(two + half, two, half); two[half] &= (uint8_t)~0x80; /* second record: no MB */
      CHECK_ERR(chipfmt_ndef_extract(two, half * 2, &r, &rl, NULL, NULL), CHIPFMT_E_NDEF); }
    { uint8_t t2[] = {0x00, 0x01, 0x03, 0xA0, 0x10, 0x0C, 0x00, 0x03, 0x03, 0xAA, 0xBB, 0xCC, 0xFE};
      CHECK_ERR(chipfmt_t2_unwrap(t2, sizeof t2, &nd, &ndl), CHIPFMT_OK); /* NULL TLV and lock-control TLV skipped */
      CHECK(ndl == 3 && nd[0] == 0xAA); }
    { uint8_t t2[] = {0xFE}; CHECK_ERR(chipfmt_t2_unwrap(t2, 1, &nd, &ndl), CHIPFMT_E_NDEF); }
    { uint8_t t2[] = {0x03, 0x09, 1, 2}; CHECK_ERR(chipfmt_t2_unwrap(t2, 4, &nd, &ndl), CHIPFMT_E_NDEF); }
    { uint8_t t2[] = {0x03, 0xFF, 0x00}; CHECK_ERR(chipfmt_t2_unwrap(t2, 3, &nd, &ndl), CHIPFMT_E_NDEF); }
    { uint8_t t2[] = {0x03, 0x00, 0xFE}; CHECK_ERR(chipfmt_t2_unwrap(t2, 3, &nd, &ndl), CHIPFMT_E_NDEF); }
    CHECK_ERR(chipfmt_t2_unwrap(NULL, 0, &nd, &ndl), CHIPFMT_E_ARG);
    /* Record with an ID field (IL) is accepted and skipped */
    {
        uint8_t il[1200]; size_t p = 0;
        il[p++] = 0x80 | 0x40 | 0x10 | 0x08 | 0x04; il[p++] = 13; il[p++] = (uint8_t)n; il[p++] = 2;
        memcpy(il + p, "ch.invalid:r1", 13); p += 13; il[p++] = 'i'; il[p++] = 'd';
        memcpy(il + p, rec, n); p += n;
        CHECK_ERR(chipfmt_ndef_extract(il, p, &r, &rl, NULL, NULL), CHIPFMT_OK);
        CHECK(rl == n);
    }
}

/* ---- sweeps and deterministic fuzz --------------------------------------- */

static uint64_t g_rng = 0x9E3779B97F4A7C15ull;
static uint64_t rnd(void)
{
    g_rng ^= g_rng << 13; g_rng ^= g_rng >> 7; g_rng ^= g_rng << 17;
    return g_rng;
}

static int fuzz_verify(void *ctx, const uint8_t kid[8], const uint8_t *m, size_t n, const uint8_t sig[64])
{
    (void)ctx; (void)kid; (void)sig;
    return (int)(m[n - 1] % 3u) - 1; /* touch the whole input, return -1, 0 or 1 */
}

static void fuzz_one(const uint8_t *p, size_t n)
{
    chipfmt_chip c;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX];
    const uint8_t *r, *lab, *nd;
    size_t rl, ll, ndl;
    chipfmt_err_t e = chipfmt_parse(p, n, &c);
    if (e == CHIPFMT_OK) {
        chipfmt_trust_t t;
        if (!spans_ok(p, n, &c)) { g_fail++; printf("FAIL span escape\n"); }
        t = chipfmt_verify(&c, UID7, sizeof UID7, fuzz_verify, NULL, scratch, sizeof scratch);
        (void)chipfmt_features(&c, t);
        (void)chipfmt_required_caps(&c);
        if (c.kind >= CHIPFMT_KIND_KEY && !c.has_sig) { g_fail++; printf("FAIL key chip without signature accepted\n"); }
    } else {
        static const chipfmt_chip zero;
        if (memcmp(&c, &zero, sizeof c) != 0) { g_fail++; printf("FAIL failed parse left data behind\n"); }
    }
    if (chipfmt_ndef_extract(p, n, &r, &rl, &lab, &ll) == CHIPFMT_OK) {
        if (!in_buf(p, n, r, rl) || !in_buf(p, n, lab, ll)) { g_fail++; printf("FAIL ndef span escape\n"); }
    }
    if (chipfmt_t2_unwrap(p, n, &nd, &ndl) == CHIPFMT_OK && !in_buf(p, n, nd, ndl)) { g_fail++; printf("FAIL t2 span escape\n"); }
}

#ifndef FUZZ_ITERS
#define FUZZ_ITERS 300000
#endif

static void test_sweeps_and_fuzz(void)
{
    static uint8_t corp[8][CHIPFMT_MAX_RECORD];
    size_t cl[8], i, j, it;
    uint8_t scratch[CHIPFMT_SIGN_INPUT_MAX], work[CHIPFMT_MAX_RECORD + 64];
    chipfmt_chip c;
    int ok_count = 0;

    cl[0] = build_tv_chip(corp[0], sizeof corp[0], true, false);
    cl[1] = build_tv_chip(corp[1], sizeof corp[1], true, true);
    cl[2] = build_tv_chip(corp[2], sizeof corp[2], false, false);
    cl[3] = build_key_chip(corp[3], sizeof corp[3]);
    cl[4] = build_link_chip(corp[4], sizeof corp[4]);
    cl[5] = build_profile_chip(corp[5], sizeof corp[5]);
    cl[6] = build_ability_chip(corp[6], sizeof corp[6], 0x0012);
    {
        uint8_t rsk[32], rpk[32], rid[8];
        memset(rsk, 0x55, 32); crypto_x25519_public_key(rpk, rsk); memset(rid, 3, 8);
        cl[7] = build_wifi_chip(corp[7], sizeof corp[7], rsk, rid, "pw");
    }

    /* every strict prefix and every one-byte extension is rejected */
    for (i = 0; i < 8; i++) {
        for (j = 0; j < cl[i]; j++) { if (chipfmt_parse(corp[i], j, &c) == CHIPFMT_OK) { g_fail++; printf("FAIL prefix %zu of %zu accepted\n", j, i); } else g_pass++; }
        memcpy(work, corp[i], cl[i]); work[cl[i]] = 0;
        CHECK(chipfmt_parse(work, cl[i] + 1, &c) != CHIPFMT_OK);
    }
    /* every single-bit flip of a signed record: rejected, or accepted but never trusted */
    for (i = 0; i < 2; i++) {
        for (j = 0; j < cl[i] * 8u; j++) {
            chipfmt_err_t e;
            memcpy(work, corp[i], cl[i]);
            work[j / 8u] ^= (uint8_t)(1u << (j % 8u));
            e = chipfmt_parse(work, cl[i], &c);
            if (e == CHIPFMT_OK) {
                ok_count++;
                if (chipfmt_verify(&c, UID7, sizeof UID7, t_verify, &KEY_A, scratch, sizeof scratch) == CHIPFMT_TRUST_OWNER) {
                    g_fail++; printf("FAIL bit flip %zu in record %zu still trusted\n", j, i);
                } else g_pass++;
            } else g_pass++;
        }
    }
    printf("sweep: %d single-bit flips of signed chips still parsed (none trusted)\n", ok_count);

    /* deterministic mutation fuzz */
    for (it = 0; it < FUZZ_ITERS; it++) {
        size_t b = (size_t)(rnd() % 8u), n = cl[b], m, k;
        memcpy(work, corp[b], n);
        m = 1u + (size_t)(rnd() % 4u);
        for (k = 0; k < m; k++) {
            size_t pos = (size_t)(rnd() % (n ? n : 1u));
            switch (rnd() % 7u) {
            case 0: work[pos] ^= (uint8_t)(1u << (rnd() % 8u)); break;
            case 1: work[pos] = 0x00; break;
            case 2: work[pos] = 0xFF; break;
            case 3: work[pos] = (uint8_t)rnd(); break;
            case 4: if (n > 1) n = pos + 1u; break;
            case 5: if (n + 1u < CHIPFMT_MAX_RECORD) { memmove(work + pos + 1, work + pos, n - pos); work[pos] = (uint8_t)rnd(); n++; } break;
            default: if (n > 1) { memmove(work + pos, work + pos + 1, n - pos - 1u); n--; } break;
            }
        }
        fuzz_one(work, n);
    }
    for (it = 0; it < FUZZ_ITERS / 3u; it++) { /* pure noise */
        size_t n = (size_t)(rnd() % 400u), k;
        for (k = 0; k < n; k++) work[k] = (uint8_t)rnd();
        if (n > 4 && (it & 1u)) { work[0] = 'C'; work[1] = 'F'; work[2] = 1; }
        fuzz_one(work, n);
    }
    /* mutated NDEF messages and Type 2 memory */
    {
        uint8_t ndef[1100], mem[1200]; size_t nn, ml;
        CHECK_ERR(chipfmt_ndef_build(corp[0], cl[0], "Living room TV", ndef, sizeof ndef, &nn), CHIPFMT_OK);
        CHECK_ERR(chipfmt_t2_wrap(ndef, nn, mem, sizeof mem, &ml), CHIPFMT_OK);
        for (it = 0; it < FUZZ_ITERS / 3u; it++) {
            size_t n = nn, pos, k;
            memcpy(work, (it & 1u) ? ndef : mem, (it & 1u) ? nn : ml);
            if (!(it & 1u)) n = ml;
            for (k = 0; k < 1u + rnd() % 3u; k++) { pos = (size_t)(rnd() % n); work[pos] = (uint8_t)rnd(); }
            if (rnd() % 5u == 0) n = (size_t)(rnd() % n);
            fuzz_one(work, n);
        }
    }
    printf("fuzz: %d mutation iterations + noise + NDEF/Type 2 mutations done\n", (int)(FUZZ_ITERS * 5 / 3));
}

/* ---- known answer and golden vector --------------------------------------- */

static void test_kat_and_golden(void)
{
    /* RFC 8032 section 7.1, test 1 (empty message): proves the vendored code is standard Ed25519. */
    static const char sk_hex[] = "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60";
    static const char pk_hex[] = "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a";
    static const char sg_hex[] = "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b";
    uint8_t seed[32], sk[64], pk[32], want_pk[32], want_sig[64], sig[64], dummy = 0;
    size_t n;
    hex2bin(sk_hex, seed, &n);
    hex2bin(pk_hex, want_pk, &n);
    hex2bin(sg_hex, want_sig, &n);
    crypto_ed25519_key_pair(sk, pk, seed);
    CHECK(memcmp(pk, want_pk, 32) == 0);
    crypto_ed25519_sign(sig, sk, &dummy, 0);
    CHECK(memcmp(sig, want_sig, 64) == 0);
    CHECK(crypto_ed25519_check(sig, pk, &dummy, 0) == 0);

    {
        uint8_t rec[CHIPFMT_MAX_RECORD], gold[CHIPFMT_MAX_RECORD];
        size_t rn = build_tv_chip(rec, sizeof rec, true, false), gn;
        hexprint("golden signed TV chip record", rec, rn);
        hexprint("test key A key id", KEY_A.id, 8);
        hexprint("test key A public key", KEY_A.pk, 32);
        if (strcmp(GOLDEN_TV_HEX, "@@GOLDEN@@") == 0) { g_fail++; printf("FAIL golden not set\n"); return; }
        hex2bin(GOLDEN_TV_HEX, gold, &gn);
        CHECK(gn == rn && memcmp(gold, rec, rn) == 0);
    }
}

int main(void)
{
    tkey_init(&KEY_A, 0x42);
    tkey_init(&KEY_B, 0x43);
    test_kat_and_golden();
    test_negatives();
    test_roundtrip_and_trust();
    test_wifi_sealed();
    test_gate_table_and_forbidden();
    test_ndef();
    test_sweeps_and_fuzz();
    if (g_fail) { printf("FAIL: %d failed, %d passed\n", g_fail, g_pass); return 1; }
    printf("PASS: %d checks\n", g_pass);
    return 0;
}
