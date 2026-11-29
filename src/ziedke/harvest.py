"""Harvesting layer: collect raw artifacts of local execution.

Three artifact families, mirroring the premise document:

1. Execution timing jitter - nanosecond deltas of a fixed workload
   (the family with validated prior art: the CPU Jitter RNG /
   jitterentropy, assessed under NIST SP 800-90B).
2. Scheduling jitter - deltas across cooperative yields, which carry
   the local scheduler / event-loop state an agent actually lives in.
3. Ephemeral state artifacts - hashes of transient process state
   (object identities, GC counters, process times) sampled per round.
   These are the "agentic byproducts": they exist only inside this
   local execution history and are never transmitted anywhere.

Raw samples are integers (nanosecond deltas). Nothing in this module
claims the samples are random; measuring how unpredictable they are
is the job of entropy.py and health.py.
"""

from __future__ import annotations

import gc
import hashlib
import os
import struct
import time
from dataclasses import dataclass, field


def _workload(rounds: int = 64, state: int = 0x9E3779B97F4A7C15) -> int:
    """A small deterministic workload whose *timing* is not deterministic."""
    x = state
    buf = bytearray(4096)
    for i in range(rounds):
        x ^= (x << 13) & 0xFFFFFFFFFFFFFFFF
        x ^= x >> 7
        x ^= (x << 17) & 0xFFFFFFFFFFFFFFFF
        buf[(x >> 11) & 0xFFF] = x & 0xFF  # scattered memory access
    return x


def timing_deltas(n: int) -> list[int]:
    """Nanosecond deltas of repeated fixed workloads."""
    deltas: list[int] = []
    state = 0x2545F4914F6CDD1D
    last = time.perf_counter_ns()
    for _ in range(n):
        state = _workload(state=state)
        now = time.perf_counter_ns()
        deltas.append(now - last)
        last = now
    return deltas


def scheduling_deltas(n: int) -> list[int]:
    """Nanosecond deltas across zero-length sleeps (scheduler yields)."""
    deltas: list[int] = []
    last = time.perf_counter_ns()
    for _ in range(n):
        time.sleep(0)
        now = time.perf_counter_ns()
        deltas.append(now - last)
        last = now
    return deltas


def _ephemeral_state_bytes() -> bytes:
    """Hash of transient local state that exists only in this process, now."""
    probe = object()
    t = os.times()
    material = struct.pack(
        "<qqqqq",
        id(probe),
        gc.get_count()[0],
        gc.get_count()[1],
        int(t.elapsed * 1e9) & 0xFFFFFFFFFFFFFFFF,
        time.perf_counter_ns(),
    ) + struct.pack("<q", os.getpid())
    return hashlib.sha3_256(material).digest()


@dataclass
class Harvest:
    """One harvest window: raw samples plus the bytes they fold into."""

    timing: list[int] = field(default_factory=list)
    scheduling: list[int] = field(default_factory=list)
    state_digests: list[bytes] = field(default_factory=list)

    @property
    def samples(self) -> list[int]:
        """All delta samples interleaved, in collection order."""
        out: list[int] = []
        for a, b in zip(self.timing, self.scheduling):
            out.append(a)
            out.append(b)
        out.extend(self.timing[len(self.scheduling):])
        out.extend(self.scheduling[len(self.timing):])
        return out

    def raw_bytes(self) -> bytes:
        """Digitisation of the noise source, SP 800-90B style.

        Each 64-bit delta contributes its low byte only. The ephemeral
        state digests are deliberately excluded here: they are already
        hash outputs, so including them would make the *measured*
        entropy of the raw source look better than it is. Estimation
        and health tests must run on the unconditioned noise.
        """
        return bytes(d & 0xFF for d in self.samples)

    def full_bytes(self) -> bytes:
        """Lossless encoding of every delta, for the extractor input."""
        out = bytearray()
        for d in self.samples:
            out.extend(struct.pack("<Q", d & 0xFFFFFFFFFFFFFFFF))
        for digest in self.state_digests:
            out.extend(digest)
        return bytes(out)


def harvest(n_timing: int = 512, n_scheduling: int = 512, n_state: int = 32) -> Harvest:
    """Collect one harvest window from this machine, right now."""
    h = Harvest()
    h.timing = timing_deltas(n_timing)
    h.scheduling = scheduling_deltas(n_scheduling)
    h.state_digests = [_ephemeral_state_bytes() for _ in range(n_state)]
    return h
