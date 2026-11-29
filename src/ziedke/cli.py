"""ZIEDKE command line.

  ziedke harvest   collect one window, report entropy + health
  ziedke keygen    harvest, condition, and derive a fresh key
  ziedke ratchet   run N successive harvests, ratcheting K(t) each time
  ziedke selftest  verify the extractor against the RFC 5869 test vector

Research prototype: derived keys are printed only because you asked
the demo for them. A production design would never print key state.
"""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .entropy import estimate
from .extractor import condition, hkdf
from .harvest import harvest
from .health import run_health_tests
from .ratchet import KeyRatchet


def _report(window) -> dict:
    digitised = window.raw_bytes()
    return {
        "ziedke_version": __version__,
        "status": "research-prototype - not production cryptography",
        "samples": {
            "timing_deltas": len(window.timing),
            "scheduling_deltas": len(window.scheduling),
            "ephemeral_state_digests": len(window.state_digests),
        },
        "entropy_estimate_on_digitised_window": estimate(digitised),
        "health_tests_sp800_90b": run_health_tests(
            [b for b in digitised]
        ),
    }


def cmd_harvest(args) -> int:
    window = harvest(args.timing, args.scheduling, args.state)
    print(json.dumps(_report(window), indent=2))
    return 0


def cmd_keygen(args) -> int:
    window = harvest(args.timing, args.scheduling, args.state)
    report = _report(window)
    health = report["health_tests_sp800_90b"]
    if not health["passed"]:
        report["key"] = None
        report["note"] = "health tests failed - no key material released"
        print(json.dumps(report, indent=2))
        return 1
    seed = condition(window.full_bytes(), length=32)
    report["seed_S_t_sha3_fingerprint"] = __import__("hashlib").sha3_256(seed).hexdigest()
    report["derived_key_hex"] = seed.hex()
    report["note"] = ("key length is only defensible if the conservative "
                      "min-entropy estimate above exceeds it")
    print(json.dumps(report, indent=2))
    return 0


def cmd_ratchet(args) -> int:
    first = harvest(args.timing, args.scheduling, args.state)
    ratchet = KeyRatchet(condition(first.full_bytes(), length=32))
    trace = [{"t": 0, "key_fingerprint_sha3": __import__("hashlib").sha3_256(ratchet.current).hexdigest()}]
    for _ in range(args.steps):
        window = harvest(args.timing, args.scheduling, args.state)
        health = run_health_tests(list(window.raw_bytes()))
        if not health["passed"]:
            trace.append({"t": ratchet.t + 1, "aborted": "health test failure"})
            print(json.dumps({"ratchet_trace": trace}, indent=2))
            return 1
        ratchet.advance(condition(window.full_bytes(), length=32))
        trace.append({"t": ratchet.t,
                      "key_fingerprint_sha3": __import__("hashlib").sha3_256(ratchet.current).hexdigest()})
    print(json.dumps({"ratchet_trace": trace,
                      "note": "fingerprints shown, never the keys themselves"},
                     indent=2))
    return 0


def cmd_selftest(args) -> int:
    # RFC 5869 Test Case 1 (SHA-256)
    okm = hkdf(
        salt=bytes.fromhex("000102030405060708090a0b0c"),
        ikm=b"\x0b" * 22,
        info=bytes.fromhex("f0f1f2f3f4f5f6f7f8f9"),
        length=42,
    )
    expected = ("3cb25f25faacd57a90434f64d0362f2a"
                "2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
                "34007208d5b887185865")
    passed = okm.hex() == expected
    print(json.dumps({"rfc5869_test_case_1": "pass" if passed else "FAIL"}))
    return 0 if passed else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ziedke", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)

    for name, fn in (("harvest", cmd_harvest), ("keygen", cmd_keygen)):
        p = sub.add_parser(name)
        p.add_argument("--timing", type=int, default=512)
        p.add_argument("--scheduling", type=int, default=512)
        p.add_argument("--state", type=int, default=32)
        p.set_defaults(fn=fn)

    p = sub.add_parser("ratchet")
    p.add_argument("--steps", type=int, default=3)
    p.add_argument("--timing", type=int, default=256)
    p.add_argument("--scheduling", type=int, default=256)
    p.add_argument("--state", type=int, default=16)
    p.set_defaults(fn=cmd_ratchet)

    p = sub.add_parser("selftest")
    p.set_defaults(fn=cmd_selftest)

    args = parser.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
