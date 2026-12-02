/*
 * chipfmt: open, versioned chip record format v1.0 (REQ-204, 214, 215, 207, 218).
 *
 * Phase 2 spike. Pure C11, no heap, no I/O, no RTOS, no RF code. Host-built and
 * host-tested; the same sources are meant to link into the MCU firmware.
 * Specification: docs/firmware/chip-format-v1.md (this header follows it).
 *
 * Safety properties (tested, see test/test_chipfmt.c):
 *  - every parse is bounds-checked against the caller's buffer; no allocation;
 *  - an unknown, truncated or malformed record returns an error and fills
 *    nothing the caller could act on (REQ-204: no action, no crash);
 *  - the format has no way to express a region, limit, security, cloud or
 *    debug change (REQ-210) and no way to say "transmit now" without the
 *    caller's confirm gate (REQ-205): gate classes come from a table in this
 *    library, never from bytes on the chip.
 *
 * All multi-byte integers inside the chip record are little-endian. NDEF
 * lengths follow the NDEF specification (big-endian).
 *
 * Licence: project licence not yet chosen (REQ-414). No third-party code here.
 */
#ifndef CHIPFMT_H
#define CHIPFMT_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/* ---- format constants ---------------------------------------------------- */

#define CHIPFMT_VERSION_MAJOR 1u
#define CHIPFMT_VERSION_MINOR 0u
#define CHIPFMT_MAGIC0 0x43u /* 'C' */
#define CHIPFMT_MAGIC1 0x46u /* 'F' */
#define CHIPFMT_HEADER_LEN 16u
#define CHIPFMT_ID_LEN 8u
#define CHIPFMT_KEYID_LEN 8u
#define CHIPFMT_SIG_LEN 64u
#define CHIPFMT_SIG_ALG_ED25519 1u
#define CHIPFMT_SIG_TRAILER_LEN (1u + CHIPFMT_KEYID_LEN + CHIPFMT_SIG_LEN) /* 73 */
#define CHIPFMT_MAX_RECORD 1024u /* hard cap for any record, above the largest tag class */
#define CHIPFMT_MAX_UID 10u
#define CHIPFMT_MAX_STEPS 16u /* REQ-214 [A] */
#define CHIPFMT_MAX_STEP_ARGS 4u
#define CHIPFMT_MAX_IR 8u
#define CHIPFMT_MAX_SIGNALS 4u
#define CHIPFMT_MAX_REFS 4u
#define CHIPFMT_MAX_SEALED 2u
#define CHIPFMT_MAX_PROFILE 16u
#define CHIPFMT_NAME_MAX 24u
#define CHIPFMT_DESC_MAX 80u
#define CHIPFMT_CONTACT_MAX 120u
#define CHIPFMT_NOTE_MAX 200u
#define CHIPFMT_SSID_MAX 32u
#define CHIPFMT_SEALED_FIXED 81u /* purpose 1 + key id 8 + eph pk 32 + nonce 24 + mac 16 */
#define CHIPFMT_SEALED_CT_MAX 96u
#define CHIPFMT_IR_RAW_MAX 100u
#define CHIPFMT_REF_SIZE_MAX (16u * 1024u * 1024u)

/* Scratch needed by chipfmt_verify / finish_signed: domain tag + uid + record. */
#define CHIPFMT_SIGN_INPUT_MAX (16u + 1u + CHIPFMT_MAX_UID + CHIPFMT_MAX_RECORD)

/* NDEF external type of the chip record. The domain part is a placeholder in the
 * reserved .invalid TLD until the brand step (O-4, REQ-421). Keep it short: it
 * costs bytes on every chip. */
#define CHIPFMT_NDEF_EXT_TYPE "ch.invalid:r1"

typedef enum {
    CHIPFMT_KIND_TOOL = 1,
    CHIPFMT_KIND_PROFILE = 2,
    CHIPFMT_KIND_ABILITY = 3,
    CHIPFMT_KIND_KEY = 4,
    CHIPFMT_KIND_LINK = 5
} chipfmt_kind_t;

#define CHIPFMT_FLAG_SIGNED 0x01u
#define CHIPFMT_FLAG_UID_BOUND 0x02u
#define CHIPFMT_FLAG_RESERVED 0xFCu /* must be zero in v1.x */

typedef enum {
    CHIPFMT_F_NAME = 0x01,
    CHIPFMT_F_DESC = 0x02,
    CHIPFMT_F_CAPS = 0x03,
    CHIPFMT_F_TOOL = 0x04,
    CHIPFMT_F_ROUTINE = 0x05,
    CHIPFMT_F_PROFILE = 0x06,
    CHIPFMT_F_ABILITY = 0x07,
    CHIPFMT_F_IR = 0x08,
    CHIPFMT_F_SIGNAL = 0x09,
    CHIPFMT_F_CONTACT = 0x0A,
    CHIPFMT_F_NOTE = 0x0B,
    CHIPFMT_F_WIFI = 0x0C,
    CHIPFMT_F_REF = 0x0D,
    CHIPFMT_F_SEALED = 0x0E,
    CHIPFMT_F_KEYCHIP = 0x0F,
    CHIPFMT_F_LINKCHIP = 0x10
} chipfmt_field_t;
/* Field ids 0x01..0x7F are critical (unknown => reject). 0x80..0xFF are
 * ignorable (unknown => skipped, still covered by the signature). 0x00 is invalid. */

/* Capability bits (REQ-209). Unknown bits are never satisfied by a device. */
#define CHIPFMT_CAP_IR (1u << 0)
#define CHIPFMT_CAP_SUBGHZ (1u << 1)
#define CHIPFMT_CAP_NFC (1u << 2)
#define CHIPFMT_CAP_RFID125 (1u << 3)
#define CHIPFMT_CAP_IBUTTON (1u << 4)
#define CHIPFMT_CAP_GPIO (1u << 5)
#define CHIPFMT_CAP_BADUSB (1u << 6)
#define CHIPFMT_CAP_LINUX (1u << 7)
#define CHIPFMT_CAP_NAVI_CONV (1u << 8)
#define CHIPFMT_CAP_VIDEO (1u << 9)

/* Tool ids (TOOL field, OPEN_TOOL step). */
enum {
    CHIPFMT_TOOL_IR = 1, CHIPFMT_TOOL_SUBGHZ = 2, CHIPFMT_TOOL_NFC = 3, CHIPFMT_TOOL_RFID125 = 4,
    CHIPFMT_TOOL_IBUTTON = 5, CHIPFMT_TOOL_GPIO = 6, CHIPFMT_TOOL_BADUSB = 7, CHIPFMT_TOOL_UART = 8,
    CHIPFMT_TOOL_LOGIC = 9, CHIPFMT_TOOL_MAX = 9
};

/* IR protocol ids (IR field). */
enum {
    CHIPFMT_IR_NEC = 1, CHIPFMT_IR_NECEXT = 2, CHIPFMT_IR_SAMSUNG32 = 3, CHIPFMT_IR_RC5 = 4,
    CHIPFMT_IR_RC6 = 5, CHIPFMT_IR_SIRC = 6, CHIPFMT_IR_KASEIKYO = 7, CHIPFMT_IR_RCA = 8,
    CHIPFMT_IR_RAW = 0x7F
};

/* Routine opcodes (REQ-214). 0x80..0xFF are never assigned and always rejected. */
enum {
    CHIPFMT_OP_OPEN_TOOL = 0x01,   /* tool id u8                     gate: none  */
    CHIPFMT_OP_WAIT = 0x02,        /* ms u16, 1..30000               gate: none  */
    CHIPFMT_OP_IR_SEND = 0x03,     /* index u8 into IR fields        gate: yes (A1) */
    CHIPFMT_OP_SIGNAL_SEND = 0x04, /* index u8 into SIGNAL fields    gate: yes (A2) */
    CHIPFMT_OP_NFC_EMULATE = 0x05, /* index u8 into REF fields       gate: yes (A3) */
    CHIPFMT_OP_BADUSB_RUN = 0x06,  /* index u8 into REF fields       gate: yes (A5) */
    CHIPFMT_OP_UART_CONSOLE = 0x07,/* baud u32, 1200..3000000        gate: none  */
    CHIPFMT_OP_LOGIC_ARM = 0x08,   /* channel mask u8 1..15, ksps u16 1..1000; none */
    CHIPFMT_OP_GPIO_POWER = 0x09,  /* rail u8 (1=3.3 V, 2=5 V), on u8 (0/1); gate: yes (proposed) */
    CHIPFMT_OP_JOIN_WIFI = 0x0A    /* no args, uses the WIFI field   gate: yes (A6) */
};

/* Profile setting keys. 0xF0..0xFF are permanently reserved and always rejected. */
enum {
    CHIPFMT_PK_BRIGHTNESS = 1,    /* 0..100 */
    CHIPFMT_PK_VOLUME = 2,        /* 0..100 */
    CHIPFMT_PK_THEME = 3,         /* 0..15 */
    CHIPFMT_PK_VIBRATION = 4,     /* 0..1 */
    CHIPFMT_PK_SCREEN_TIMEOUT = 5,/* seconds 0..600 */
    CHIPFMT_PK_IR_REPEAT = 6,     /* 1..10 */
    CHIPFMT_PK_LED_BRIGHTNESS = 7 /* 0..100 */
};

/* Sealed secret purposes. */
enum { CHIPFMT_SEAL_WIFI_PSK = 1, CHIPFMT_SEAL_SCRIPT_SECRET = 2, CHIPFMT_SEAL_GENERIC = 3 };

/* Key chip mode mask (REQ-216). */
#define CHIPFMT_KEYMODE_BADUSB (1u << 0)
#define CHIPFMT_KEYMODE_GPIO_POWER (1u << 1)
#define CHIPFMT_KEYMODE_LAB (1u << 2)
#define CHIPFMT_KEYMODE_ALL 0x07u

/* ---- errors -------------------------------------------------------------- */

typedef enum {
    CHIPFMT_OK = 0,
    CHIPFMT_E_ARG,            /* NULL or impossible argument (programming error) */
    CHIPFMT_E_TRUNCATED,      /* record shorter than its own header says */
    CHIPFMT_E_MAGIC,
    CHIPFMT_E_VERSION,        /* major version not supported */
    CHIPFMT_E_KIND,
    CHIPFMT_E_FLAGS,          /* reserved flag bits set */
    CHIPFMT_E_LENGTH,         /* header length does not match the buffer exactly */
    CHIPFMT_E_SIZE,           /* over CHIPFMT_MAX_RECORD or over a tag class */
    CHIPFMT_E_FIELD,          /* field framing broken, id 0, or overruns the body */
    CHIPFMT_E_FIELD_CRITICAL, /* unknown critical field */
    CHIPFMT_E_FIELD_DUP,
    CHIPFMT_E_FIELD_NOT_ALLOWED, /* known field, not allowed for this kind */
    CHIPFMT_E_FIELD_MISSING,
    CHIPFMT_E_UTF8,           /* not valid, display-safe UTF-8 */
    CHIPFMT_E_RANGE,          /* value outside the allowed range or length */
    CHIPFMT_E_STEPS,          /* routine empty or over 16 steps, or step framing broken */
    CHIPFMT_E_OPCODE,         /* unknown routine opcode */
    CHIPFMT_E_FORBIDDEN,      /* in a permanently reserved range (REQ-210) */
    CHIPFMT_E_INDEX,          /* step refers to a data field that does not exist */
    CHIPFMT_E_SIG_ALG,
    CHIPFMT_E_SIG_REQUIRED,   /* kind requires a signature */
    CHIPFMT_E_UID_REQUIRED,   /* kind requires a UID-bound signature */
    CHIPFMT_E_NDEF,           /* NDEF or Type 2 framing error */
    CHIPFMT_E_NOSPACE,        /* output buffer too small */
    CHIPFMT_E_SIGN,           /* signing callback failed */
    CHIPFMT_E__COUNT
} chipfmt_err_t;

const char *chipfmt_strerror(chipfmt_err_t e);

/* ---- decoded record ------------------------------------------------------ */

/* Spans point into the caller's record buffer: keep it alive while using them. */
typedef struct {
    const uint8_t *p;
    uint8_t len;
} chipfmt_str;

typedef struct {
    uint8_t op;
    uint8_t nargs;
    uint8_t arg[CHIPFMT_MAX_STEP_ARGS];
    bool needs_gate; /* derived from the library table, never from the chip */
} chipfmt_step;

typedef struct {
    uint8_t proto;       /* CHIPFMT_IR_* */
    uint8_t repeat;      /* non-raw */
    uint32_t addr, cmd;  /* non-raw */
    uint8_t carrier_khz; /* raw */
    uint8_t n_raw;       /* raw: number of durations (mark, space, ...) */
    const uint8_t *raw;  /* raw: n_raw little-endian u16, units of 10 us */
} chipfmt_ir;

typedef struct {
    uint8_t cls;         /* the chip's claim only; never trusted (REQ-084) */
    const uint8_t *body; /* opaque: semantics live outside this library */
    uint8_t len;
} chipfmt_signal;

typedef struct {
    uint8_t kind; /* 1 = content on the device's microSD, named by hash */
    uint32_t size;
    uint8_t hash[32]; /* BLAKE2b-256 of the off-chip content */
} chipfmt_ref;

typedef struct {
    uint8_t purpose;
    uint8_t recipient_key_id[CHIPFMT_KEYID_LEN];
    uint8_t eph_pk[32];
    uint8_t nonce[24];
    uint8_t mac[16];
    const uint8_t *ct;
    uint8_t ct_len;
} chipfmt_sealed;

typedef struct {
    uint8_t key;
    uint16_t value;
} chipfmt_setting;

typedef struct {
    uint8_t ver_major, ver_minor, kind, flags;
    uint8_t chip_id[CHIPFMT_ID_LEN];

    chipfmt_str name, desc, contact, note;
    bool has_caps;
    uint32_t caps;

    bool has_tool;
    uint8_t tool_id;
    chipfmt_str tool_preset;

    uint8_t n_steps;
    chipfmt_step steps[CHIPFMT_MAX_STEPS];

    uint8_t n_settings;
    chipfmt_setting settings[CHIPFMT_MAX_PROFILE];

    bool has_ability;
    uint16_t ability_id, ability_param;

    uint8_t n_ir;
    chipfmt_ir ir[CHIPFMT_MAX_IR];
    uint8_t n_signals;
    chipfmt_signal signals[CHIPFMT_MAX_SIGNALS];
    uint8_t n_refs;
    chipfmt_ref refs[CHIPFMT_MAX_REFS];
    uint8_t n_sealed;
    chipfmt_sealed sealed[CHIPFMT_MAX_SEALED];

    bool has_wifi;
    uint8_t wifi_security; /* 0 open, 1 WPA2-PSK, 2 WPA3-SAE */
    chipfmt_str wifi_ssid;

    bool has_keychip;
    uint8_t key_modes;
    uint16_t key_window_s; /* 0 = only while in the slot */
    uint8_t key_auth_slot;

    bool has_linkchip;
    uint8_t link_fp[8];
    uint8_t link_secure_file;
    uint8_t link_auth_slot;

    uint8_t n_ignored; /* unknown ignorable fields skipped */

    /* signature */
    bool has_sig;
    uint8_t sig_alg;
    uint8_t sig_key_id[CHIPFMT_KEYID_LEN];
    uint8_t sig[CHIPFMT_SIG_LEN];
    const uint8_t *signed_ptr; /* header + body, as covered by the signature */
    size_t signed_len;
} chipfmt_chip;

/* Structural parse and full semantic validation, no keys needed. On any error
 * *out is zeroed. Never reads outside rec[0..len). */
chipfmt_err_t chipfmt_parse(const uint8_t *rec, size_t len, chipfmt_chip *out);

/* ---- operation table and capability helpers ----------------------------- */

typedef struct {
    bool valid;
    bool needs_gate;
    uint8_t min_args, max_args;
    uint32_t caps;
} chipfmt_op_info;

chipfmt_op_info chipfmt_op_lookup(uint8_t op);
uint32_t chipfmt_tool_caps(uint8_t tool_id);
/* Declared CAPS union the capabilities every step and data field needs. */
uint32_t chipfmt_required_caps(const chipfmt_chip *c);

/* ---- signature, trust and policy ---------------------------------------- */

/* Returns 1 valid, 0 invalid signature, -1 key not trusted by this device. */
typedef int (*chipfmt_verify_fn)(void *ctx, const uint8_t key_id[CHIPFMT_KEYID_LEN],
                                 const uint8_t *msg, size_t msg_len,
                                 const uint8_t sig[CHIPFMT_SIG_LEN]);
/* Writes a 64-byte signature over msg. Returns 0 on success. */
typedef int (*chipfmt_sign_fn)(void *ctx, const uint8_t *msg, size_t msg_len,
                               uint8_t sig_out[CHIPFMT_SIG_LEN]);

typedef enum {
    CHIPFMT_TRUST_UNSIGNED = 0,   /* no signature: restricted mode */
    CHIPFMT_TRUST_UNKNOWN_KEY,    /* signed by a key this device does not trust: restricted */
    CHIPFMT_TRUST_BAD_SIGNATURE,  /* signature does not verify: restricted, warn (REQ-171) */
    CHIPFMT_TRUST_OWNER           /* valid signature by a trusted key */
} chipfmt_trust_t;

/* Builds the exact bytes the signature covers. Returns length or 0 if cap too small. */
size_t chipfmt_sign_input(const uint8_t *rec_signed_part, size_t signed_len, bool uid_bound,
                          const uint8_t *uid, size_t uid_len, uint8_t *out, size_t cap);

/* scratch must hold CHIPFMT_SIGN_INPUT_MAX bytes. UID-bound chips need a UID. */
chipfmt_trust_t chipfmt_verify(const chipfmt_chip *c, const uint8_t *uid, size_t uid_len,
                               chipfmt_verify_fn fn, void *ctx, uint8_t *scratch,
                               size_t scratch_len);

/* What the caller may do with the chip (REQ-207). Restricted mode is
 * display, open a tool screen, and offer a user-confirmed import of data as
 * untrusted. Nothing here ever replaces the confirm gate (REQ-205). */
#define CHIPFMT_USE_DISPLAY (1u << 0)
#define CHIPFMT_USE_OPEN_TOOL (1u << 1)
#define CHIPFMT_USE_IMPORT_UNTRUSTED (1u << 2)
#define CHIPFMT_USE_ROUTINE (1u << 3)
#define CHIPFMT_USE_PROFILE (1u << 4)
#define CHIPFMT_USE_ABILITY_COSMETIC (1u << 5)
#define CHIPFMT_USE_ABILITY_SKILL (1u << 6)
#define CHIPFMT_USE_DATA_OWNER (1u << 7) /* IR codes / signals count as the owner's (REQ-051 provenance) */
#define CHIPFMT_USE_WIFI (1u << 8)
#define CHIPFMT_USE_UNSEAL (1u << 9)
#define CHIPFMT_USE_KEYCHIP (1u << 10)
#define CHIPFMT_USE_LINK (1u << 11)
uint32_t chipfmt_features(const chipfmt_chip *c, chipfmt_trust_t trust);

/* ---- encoder ------------------------------------------------------------- */

typedef struct {
    uint8_t *buf;
    size_t cap, len;
    chipfmt_err_t err; /* sticky: first failure wins */
    uint8_t flags;
} chipfmt_builder;

void chipfmt_b_init(chipfmt_builder *b, uint8_t *buf, size_t cap, uint8_t kind, uint8_t flags,
                    const uint8_t chip_id[CHIPFMT_ID_LEN]);
void chipfmt_b_field(chipfmt_builder *b, uint8_t id, const void *val, size_t len);
void chipfmt_b_name(chipfmt_builder *b, const char *s);
void chipfmt_b_desc(chipfmt_builder *b, const char *s);
void chipfmt_b_note(chipfmt_builder *b, const char *s);
void chipfmt_b_contact(chipfmt_builder *b, const char *s);
void chipfmt_b_caps(chipfmt_builder *b, uint32_t caps);
void chipfmt_b_tool(chipfmt_builder *b, uint8_t tool_id, const char *preset_or_null);
void chipfmt_b_routine(chipfmt_builder *b, const chipfmt_step *steps, size_t n);
void chipfmt_b_profile(chipfmt_builder *b, const chipfmt_setting *s, size_t n);
void chipfmt_b_ability(chipfmt_builder *b, uint16_t id, uint16_t param);
void chipfmt_b_ir(chipfmt_builder *b, uint8_t proto, uint32_t addr, uint32_t cmd, uint8_t repeat);
void chipfmt_b_ir_raw(chipfmt_builder *b, uint8_t carrier_khz, const uint16_t *dur_10us, size_t n);
void chipfmt_b_signal(chipfmt_builder *b, uint8_t cls, const uint8_t *body, size_t len);
void chipfmt_b_wifi(chipfmt_builder *b, uint8_t security, const char *ssid);
void chipfmt_b_ref(chipfmt_builder *b, uint8_t kind, uint32_t size, const uint8_t hash[32]);
void chipfmt_b_sealed(chipfmt_builder *b, uint8_t purpose, const uint8_t recipient_key_id[8],
                      const uint8_t eph_pk[32], const uint8_t nonce[24], const uint8_t mac[16],
                      const uint8_t *ct, size_t ct_len);
void chipfmt_b_keychip(chipfmt_builder *b, uint8_t modes, uint16_t window_s, uint8_t auth_slot);
void chipfmt_b_linkchip(chipfmt_builder *b, const uint8_t fp[8], uint8_t secure_file,
                        uint8_t auth_slot);

/* Unsigned records: flags must not include SIGNED. The result is re-parsed;
 * the encoder cannot emit a record this library would reject. */
chipfmt_err_t chipfmt_b_finish(chipfmt_builder *b, size_t *out_len);
/* Signed records: flags must include SIGNED. uid is required if UID_BOUND. */
chipfmt_err_t chipfmt_b_finish_signed(chipfmt_builder *b, const uint8_t key_id[CHIPFMT_KEYID_LEN],
                                      chipfmt_sign_fn sign, void *ctx, const uint8_t *uid,
                                      size_t uid_len, uint8_t *scratch, size_t scratch_len,
                                      size_t *out_len);

/* ---- NDEF and Type 2 wrapper (REQ-218) ----------------------------------- */

/* Builds an NDEF message: record 1 a Text record (language "en") holding
 * label_text, record 2 the external-type record carrying the chip record.
 * label_text is for phones only: unsigned, never holds a secret. */
chipfmt_err_t chipfmt_ndef_build(const uint8_t *rec, size_t rec_len, const char *label_text,
                                 uint8_t *out, size_t cap, size_t *out_len);
/* Finds the chip record (and the label, if any) in an NDEF message. Strict:
 * chunked records, missing MB/ME, more than 4 records, two chip records,
 * or any overrun are rejected. label may be NULL. */
chipfmt_err_t chipfmt_ndef_extract(const uint8_t *ndef, size_t len, const uint8_t **rec,
                                   size_t *rec_len, const uint8_t **label, size_t *label_len);
/* True if the label text starts with the chip's NAME followed by end or LF. */
bool chipfmt_label_matches(const chipfmt_chip *c, const uint8_t *label, size_t label_len);

/* NFC Forum Type 2 tag memory: NDEF TLV (0x03) + terminator (0xFE). */
chipfmt_err_t chipfmt_t2_wrap(const uint8_t *ndef, size_t len, uint8_t *out, size_t cap,
                              size_t *out_len);
chipfmt_err_t chipfmt_t2_unwrap(const uint8_t *mem, size_t len, const uint8_t **ndef,
                                size_t *ndef_len);

/* Capacity for the NDEF message per tag class (REQ-208). */
typedef enum {
    CHIPFMT_TAG_NTAG213 = 0,   /* Type 2, 144 bytes user memory */
    CHIPFMT_TAG_NTAG215,       /* Type 2, 504 bytes */
    CHIPFMT_TAG_NTAG216,       /* Type 2, 888 bytes */
    CHIPFMT_TAG_T4T_NDEF_FILE, /* Type 4 (NTAG 424 DNA class), 256-byte NDEF file incl. 2-byte NLEN */
    CHIPFMT_TAG__COUNT
} chipfmt_tag_class;
const char *chipfmt_tag_name(chipfmt_tag_class c);
size_t chipfmt_tag_user_bytes(chipfmt_tag_class c);
/* Bytes the whole NDEF message occupies in the tag's memory, including TLV or NLEN overhead. */
size_t chipfmt_tag_footprint(chipfmt_tag_class c, size_t ndef_len);
bool chipfmt_tag_fits(chipfmt_tag_class c, size_t ndef_len);

#ifdef __cplusplus
}
#endif
#endif /* CHIPFMT_H */
