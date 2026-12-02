#!/usr/bin/env python3
"""Independent decoder for chip format v1 (written from docs/firmware/chip-format-v1.md, not from the C code).
Usage: chipdump.py HEX [--pub HEX_PUBLIC_KEY] [--uid HEX]
Checks framing, field walk, key id (BLAKE2b-256 of the public key, first 8 bytes) and the Ed25519
signature over  b"chipfmt-v1\0" [+ len(uid) + uid if UID_BOUND] + header+body.  Needs `cryptography` for the signature."""
import hashlib, struct, sys

NAMES = {1:"NAME",2:"DESC",3:"CAPS",4:"TOOL",5:"ROUTINE",6:"PROFILE",7:"ABILITY",8:"IR",9:"SIGNAL",10:"CONTACT",
         11:"NOTE",12:"WIFI",13:"REF",14:"SEALED",15:"KEYCHIP",16:"LINKCHIP"}

def decode(rec, pub=None, uid=b""):
    assert rec[:2] == b"CF", "magic"
    major, minor, kind, flags = rec[2], rec[3], rec[4], rec[5]
    assert major == 1 and not flags & 0xFC
    body_len = struct.unpack_from("<H", rec, 6)[0]
    signed = bool(flags & 1)
    assert len(rec) == 16 + body_len + (73 if signed else 0), "length"
    out = {"kind": kind, "flags": flags, "chip_id": rec[8:16].hex(), "fields": []}
    pos, end = 16, 16 + body_len
    while pos < end:
        fid, ln = rec[pos], rec[pos + 1]
        val = rec[pos + 2:pos + 2 + ln]
        assert pos + 2 + ln <= end
        out["fields"].append((NAMES.get(fid, hex(fid)), val.hex() if fid not in (1, 2) else val.decode()))
        pos += 2 + ln
    if signed:
        alg, kid, sig = rec[end], rec[end + 1:end + 9], rec[end + 9:end + 73]
        assert alg == 1
        out["key_id"] = kid.hex()
        msg = b"chipfmt-v1\x00" + ((bytes([len(uid)]) + uid) if flags & 2 else b"") + rec[:end]
        if pub:
            assert hashlib.blake2b(pub, digest_size=32).digest()[:8] == kid, "key id does not match public key"
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
            Ed25519PublicKey.from_public_bytes(pub).verify(sig, msg)  # raises on failure
            out["signature"] = "valid"
    return out

if __name__ == "__main__":
    a = sys.argv[1:]
    pub = bytes.fromhex(a[a.index("--pub") + 1]) if "--pub" in a else None
    uid = bytes.fromhex(a[a.index("--uid") + 1]) if "--uid" in a else b""
    r = decode(bytes.fromhex(a[0]), pub, uid)
    for k, v in r.items():
        print(k, v)
