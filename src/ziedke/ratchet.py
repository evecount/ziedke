"""Key evolution: the ratchet K(t) -> K(t+1).

K(t+1) = HKDF-Expand( K(t), S(t) || "ZIEDKE-RATCHET-v1" )

Each harvest window contributes a fresh seed S(t). Folding it into
the current key state gives the two properties a static key lacks:

- Forward secrecy: compromise of K(t+1) does not reveal K(t),
  because HKDF expansion is one-way.
- Post-compromise recovery: once fresh, unobserved local entropy is
  folded in, a previously compromised state heals - provided the new
  harvest was genuinely unobserved, which is exactly the property
  the entropy research programme has to establish.

Binding to a post-quantum KEM (ML-KEM, FIPS 203) belongs at the
application layer: S(t) / K(t) are suitable seed material for key
generation, they are not themselves a KEM.
"""

from __future__ import annotations

from .extractor import hkdf_expand

_CONTEXT = b"ZIEDKE-RATCHET-v1"


class KeyRatchet:
    """A continuously evolving 32-byte local key state."""

    def __init__(self, initial_seed: bytes):
        if len(initial_seed) < 16:
            raise ValueError("initial seed too short")
        self._k = initial_seed[:32].ljust(32, b"\x00")
        self.t = 0

    @property
    def current(self) -> bytes:
        return self._k

    def advance(self, seed: bytes) -> bytes:
        """Fold a fresh harvest seed S(t) in and return K(t+1)."""
        self._k = hkdf_expand(self._k, seed + _CONTEXT, 32)
        self.t += 1
        return self._k
