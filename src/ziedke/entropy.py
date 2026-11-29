"""Entropy estimation: Shannon entropy and min-entropy.

Shannon entropy  H(X)   = -sum_i P(x_i) log2 P(x_i)
Min-entropy      H_inf  = -log2( max_i P(x_i) )

Min-entropy is the conservative, security-relevant quantity: it is
set entirely by the single most likely outcome. A source can have
high Shannon entropy and low min-entropy; keys must be budgeted
against min-entropy, never against Shannon entropy alone.

The most-common-value (MCV) estimator below follows the spirit of
NIST SP 800-90B section 6.3.1, including an upper confidence bound on
the most-common probability. It is one estimator, not the full
SP 800-90B non-IID estimator suite, and passing it is not validation.
"""

from __future__ import annotations

import math
from collections import Counter

# z for a 99% one-sided confidence bound, as used in SP 800-90B MCV.
_Z_99 = 2.5758293035489004


def shannon_entropy_bits_per_symbol(symbols: bytes | list[int]) -> float:
    if not symbols:
        return 0.0
    counts = Counter(symbols)
    n = len(symbols)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def min_entropy_mcv(symbols: bytes | list[int]) -> float:
    """Empirical min-entropy per symbol from the most common value."""
    if not symbols:
        return 0.0
    counts = Counter(symbols)
    p_max = max(counts.values()) / len(symbols)
    return -math.log2(p_max)


def min_entropy_mcv_upper_bound(symbols: bytes | list[int]) -> float:
    """SP 800-90B-style MCV estimate with a 99% upper confidence bound.

    p_u = p_hat + z * sqrt(p_hat (1 - p_hat) / N);  H = -log2(p_u).
    This is the number to budget keys against: it assumes the most
    common value is as common as the data plausibly allows.
    """
    if not symbols:
        return 0.0
    counts = Counter(symbols)
    n = len(symbols)
    p_hat = max(counts.values()) / n
    p_u = min(1.0, p_hat + _Z_99 * math.sqrt(p_hat * (1.0 - p_hat) / n))
    return -math.log2(p_u)


def estimate(symbols: bytes) -> dict:
    """Full estimate block for one digitised harvest window."""
    return {
        "symbols": len(symbols),
        "distinct_symbols": len(set(symbols)),
        "shannon_bits_per_byte": round(shannon_entropy_bits_per_symbol(symbols), 4),
        "min_entropy_bits_per_byte_empirical": round(min_entropy_mcv(symbols), 4),
        "min_entropy_bits_per_byte_mcv_99pct": round(
            min_entropy_mcv_upper_bound(symbols), 4
        ),
        "estimated_total_min_entropy_bits_conservative": round(
            min_entropy_mcv_upper_bound(symbols) * len(symbols), 1
        ),
    }
