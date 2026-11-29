"""ZIEDKE - Zero-Infrastructure Entropy & Dynamic Key Engine.

A research prototype by Gwendalynn Lim.

Thesis: the byproducts of local agentic execution - timing jitter,
scheduling variance, ephemeral state mutations, trajectory deviance -
are a candidate entropy source for key formation, measurable with
Shannon entropy and (conservatively) min-entropy, conditionable with
standard extractors, and usable to ratchet keys K(t) -> K(t+1).

Status: RESEARCH PROTOTYPE. The entropy claims made here are
measurements to be tested, not certifications. Do not use this code
to protect production data.
"""

__version__ = "0.1.0"
__author__ = "Gwendalynn Lim"
