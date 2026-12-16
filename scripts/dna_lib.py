#!/usr/bin/env python3
"""DNA core library: canonical JSON, SHA-256 hash chain, Ed25519.

Pure stdlib. Ed25519 implemented from RFC 8032 (slow, correct; verified
against the RFC test vector in tests/test_dna.py). A signature proves
control of that key at signing time — not that a named human or model
is behind it. Identity control needs separate verification.
"""
import hashlib, json

# --- canonical form -------------------------------------------------------
def canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode("utf-8")

def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

GENESIS = "0" * 64

def record_hash(record: dict) -> str:
    """Hash of a record excluding its own hash/signature fields."""
    body = {k: v for k, v in record.items() if k not in ("hash", "signature")}
    return sha256_hex(canon(body))

# --- Ed25519 (RFC 8032) ---------------------------------------------------
_b, _q = 256, 2**255 - 19
_l = 2**252 + 27742317777372353535851937790883648493
_d = -121665 * pow(121666, _q - 2, _q) % _q
_I = pow(2, (_q - 1) // 4, _q)

def _H(m): return hashlib.sha512(m).digest()
def _expmod(b, e, m):
    return pow(b, e, m)
def _inv(x): return pow(x, _q - 2, _q)
def _xrecover(y):
    xx = (y * y - 1) * _inv(_d * y * y + 1)
    x = pow(xx, (_q + 3) // 8, _q)
    if (x * x - xx) % _q != 0:
        x = (x * _I) % _q
    if x % 2 != 0:
        x = _q - x
    return x
_By = 4 * _inv(5) % _q
_Bx = _xrecover(_By)
_B = [_Bx % _q, _By % _q]

def _edwards(P, Q):
    x1, y1 = P; x2, y2 = Q
    denom = _inv(1 + _d * x1 * x2 * y1 * y2)
    x3 = (x1 * y2 + x2 * y1) * denom % _q
    denom2 = _inv(1 - _d * x1 * x2 * y1 * y2)
    y3 = (y1 * y2 + x1 * x2) * denom2 % _q
    return [x3, y3]

def _scalarmult(P, e):
    if e == 0:
        return [0, 1]
    Q = _scalarmult(P, e // 2)
    Q = _edwards(Q, Q)
    if e & 1:
        Q = _edwards(Q, P)
    return Q

def _encodeint(y):
    return y.to_bytes(_b // 8, "little")
def _encodepoint(P):
    x, y = P
    bits = [(y >> i) & 1 for i in range(_b - 1)] + [x & 1]
    return bytes(sum(bits[i * 8 + j] << j for j in range(8))
                 for i in range(_b // 8))
def _bit(h, i):
    return (h[i // 8] >> (i % 8)) & 1
def _decodeint(s):
    return int.from_bytes(s, "little")
def _decodepoint(s):
    y = sum(2**i * _bit(s, i) for i in range(_b - 1))
    x = _xrecover(y)
    if x & 1 != _bit(s, _b - 1):
        x = _q - x
    return [x, y]
def _Hint(m):
    h = _H(m)
    return sum(2**i * _bit(h, i) for i in range(2 * _b))

def _secret_expand(seed: bytes):
    h = _H(seed)
    a = 2**(_b - 2) + sum(2**i * _bit(h, i) for i in range(3, _b - 2))
    return a, h

def ed25519_publickey(seed: bytes) -> bytes:
    a, _ = _secret_expand(seed)
    return _encodepoint(_scalarmult(_B, a))

def ed25519_sign(seed: bytes, msg: bytes) -> bytes:
    a, h = _secret_expand(seed)
    pk = _encodepoint(_scalarmult(_B, a))
    r = _Hint(h[_b // 8:_b // 4] + msg)
    R = _scalarmult(_B, r)
    S = (r + _Hint(_encodepoint(R) + pk + msg) * a) % _l
    return _encodepoint(R) + _encodeint(S)

def ed25519_verify(pk: bytes, msg: bytes, sig: bytes) -> bool:
    if len(sig) != 64 or len(pk) != 32:
        return False
    try:
        R = _decodepoint(sig[:32])
        A = _decodepoint(pk)
        S = _decodeint(sig[32:])
        if S >= _l:
            return False
        h = _Hint(sig[:32] + pk + msg)
        return _scalarmult(_B, S) == _edwards(R, _scalarmult(A, h))
    except Exception:
        return False

# --- events ---------------------------------------------------------------
EVENT_TYPES = {"contribution", "receipt", "verification", "decision",
               "dissent", "challenge", "fork", "exit", "amendment"}
DECISION_STATUSES = {"PROPOSED", "SUPPORTED", "CONTESTED",
                     "ACCEPTED_VOLUNTARILY", "REJECTED", "SUPERSEDED",
                     "UNRESOLVED"}

def make_event(event_id, ts, author, etype, subject, content,
               prev_hash, status=None, evidence_refs=None,
               author_key_id=None, seed=None):
    """Build an event; sign with seed (32 bytes) if given."""
    ev = {"event_id": event_id, "type": etype, "project_id": "the-consciousness",
          "timestamp": ts, "author": author, "author_key_id": author_key_id,
          "subject": subject, "status": status, "content": content,
          "evidence_refs": evidence_refs or [], "prev_hash": prev_hash}
    ev["hash"] = record_hash(ev)
    ev["signature"] = (ed25519_sign(seed, bytes.fromhex(ev["hash"])).hex()
                       if seed else None)
    return ev

def verify_event_chain(events, public_keys=None):
    """Return (errors, warnings). public_keys: {author_key_id: hex pk}."""
    errors, warnings = [], []
    prev = GENESIS
    seen_ids = set()
    for i, ev in enumerate(events, 1):
        eid = ev.get("event_id", f"line{i}")
        if eid in seen_ids:
            errors.append(f"{eid}: duplicate event_id")
        seen_ids.add(eid)
        if ev.get("type") not in EVENT_TYPES:
            errors.append(f"{eid}: unknown type {ev.get('type')!r}")
        if ev.get("status") is not None and ev["status"] not in DECISION_STATUSES:
            errors.append(f"{eid}: unknown status {ev['status']!r}")
        if ev.get("prev_hash") != prev:
            errors.append(f"{eid}: prev_hash mismatch (chain broken/reordered)")
        if ev.get("hash") != record_hash(ev):
            errors.append(f"{eid}: hash mismatch (edited after the fact?)")
        sig, kid = ev.get("signature"), ev.get("author_key_id")
        if sig:
            pk = (public_keys or {}).get(kid)
            if not pk:
                warnings.append(f"{eid}: signed but no public key for {kid!r} — unverifiable here")
            elif not ed25519_verify(bytes.fromhex(pk),
                                    bytes.fromhex(ev["hash"]),
                                    bytes.fromhex(sig)):
                errors.append(f"{eid}: signature INVALID for key {kid!r}")
        else:
            warnings.append(f"{eid}: unsigned (relay record, not author's signature)")
        prev = ev.get("hash", prev)
    return errors, warnings
