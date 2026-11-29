"""Conditioning / extraction: raw artifacts -> uniform seed S(t).

HKDF (RFC 5869) over SHA-256, with a SHA3-256 pre-conditioning pass.
The Leftover Hash Lemma is the theory: from a source with at least k
bits of (conditional) min-entropy, a suitable hash extractor yields
output statistically close to uniform, of length at most
k - 2 log2(1/epsilon). The extractor cannot create entropy; it can
only concentrate what the harvest actually contained. That is why
key length here is budgeted from the conservative MCV estimate.
"""

from __future__ import annotations

import hashlib
import hmac as hmac_mod

_HASH = hashlib.sha256
_HASH_LEN = 32


def hkdf_extract(salt: bytes, ikm: bytes) -> bytes:
    if not salt:
        salt = b"\x00" * _HASH_LEN
    return hmac_mod.new(salt, ikm, _HASH).digest()


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    out = b""
    t = b""
    counter = 1
    while len(out) < length:
        t = hmac_mod.new(prk, t + info + bytes([counter]), _HASH).digest()
        out += t
        counter += 1
    return out[:length]


def hkdf(salt: bytes, ikm: bytes, info: bytes, length: int) -> bytes:
    return hkdf_expand(hkdf_extract(salt, ikm), info, length)


def condition(raw: bytes, context: bytes = b"ZIEDKE-v1", length: int = 32) -> bytes:
    """Condition one harvest window into a uniform seed S(t).

    SHA3-256 first (the vetted conditioning pattern used by the
    assessed CPU-jitter sources), then HKDF keyed with the context
    string so different deployments derive unrelated seeds.
    """
    pre = hashlib.sha3_256(raw).digest()
    return hkdf(salt=context, ikm=pre + raw, info=b"seed:" + context,
                length=length)
