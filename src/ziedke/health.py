"""Online health tests, following NIST SP 800-90B section 4.4.

Two continuous tests, run on raw samples before conditioning:

- Repetition Count Test (RCT, 4.4.1): fails if one value repeats
  C or more times in a row, C = 1 + ceil(-log2(alpha) / H).
- Adaptive Proportion Test (APT, 4.4.2): over a window of W = 512
  non-binary samples, fails if the window's first value occurs at
  least C times, where C is the smallest count whose binomial upper
  tail under the claimed per-sample min-entropy H is <= alpha.

These tests detect a stuck or collapsing source. Passing them does
not prove an entropy claim; failing them must stop key output.
Defaults: H = 1 bit per sample (the claim assessed for the validated
CPU-jitter sources), alpha = 2^-20.
"""

from __future__ import annotations

import math

DEFAULT_H = 1.0
DEFAULT_ALPHA = 2.0**-20
APT_WINDOW = 512


def rct_cutoff(h: float = DEFAULT_H, alpha: float = DEFAULT_ALPHA) -> int:
    return 1 + math.ceil(-math.log2(alpha) / h)


def repetition_count_test(samples: list[int] | bytes, h: float = DEFAULT_H,
                          alpha: float = DEFAULT_ALPHA) -> dict:
    cutoff = rct_cutoff(h, alpha)
    run = 1
    max_run = 1
    prev = None
    for s in samples:
        if s == prev:
            run += 1
            max_run = max(max_run, run)
        else:
            run = 1
            prev = s
    return {"test": "repetition_count", "cutoff": cutoff,
            "max_run": max_run, "passed": max_run < cutoff}


def _binomial_upper_tail(w: int, c: int, p: float) -> float:
    return sum(math.comb(w, k) * p**k * (1 - p) ** (w - k)
               for k in range(c, w + 1))


def apt_cutoff(h: float = DEFAULT_H, alpha: float = DEFAULT_ALPHA,
               w: int = APT_WINDOW) -> int:
    p = 2.0 ** (-h)
    for c in range(1, w + 2):
        if _binomial_upper_tail(w, c, p) <= alpha:
            return c
    return w + 1


def adaptive_proportion_test(samples: list[int] | bytes, h: float = DEFAULT_H,
                             alpha: float = DEFAULT_ALPHA,
                             w: int = APT_WINDOW) -> dict:
    cutoff = apt_cutoff(h, alpha, w)
    worst = 0
    windows = 0
    seq = list(samples)
    for start in range(0, len(seq) - w + 1, w):
        window = seq[start:start + w]
        count = window.count(window[0])
        worst = max(worst, count)
        windows += 1
    return {"test": "adaptive_proportion", "cutoff": cutoff,
            "window": w, "windows_checked": windows,
            "max_first_value_count": worst,
            "passed": windows == 0 or worst < cutoff}


def run_health_tests(samples: list[int] | bytes, h: float = DEFAULT_H,
                     alpha: float = DEFAULT_ALPHA) -> dict:
    rct = repetition_count_test(samples, h, alpha)
    apt = adaptive_proportion_test(samples, h, alpha)
    return {"assessed_min_entropy_per_sample": h,
            "alpha": alpha,
            "repetition_count": rct,
            "adaptive_proportion": apt,
            "passed": bool(rct["passed"] and apt["passed"])}
