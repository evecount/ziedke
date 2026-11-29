import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ziedke.entropy import (min_entropy_mcv, shannon_entropy_bits_per_symbol)
from ziedke.extractor import condition, hkdf
from ziedke.harvest import harvest
from ziedke.health import (adaptive_proportion_test, repetition_count_test,
                           rct_cutoff)
from ziedke.ratchet import KeyRatchet


class EntropyMath(unittest.TestCase):
    def test_uniform_byte_source(self):
        data = bytes(range(256)) * 16
        self.assertAlmostEqual(shannon_entropy_bits_per_symbol(data), 8.0, places=6)
        self.assertAlmostEqual(min_entropy_mcv(data), 8.0, places=6)

    def test_constant_source_has_zero_entropy(self):
        data = b"\x07" * 1000
        self.assertEqual(shannon_entropy_bits_per_symbol(data), 0.0)
        self.assertEqual(min_entropy_mcv(data), 0.0)

    def test_biased_source_min_below_shannon(self):
        data = b"\x00" * 500 + bytes(range(1, 256)) * 2
        self.assertLess(min_entropy_mcv(data),
                        shannon_entropy_bits_per_symbol(data))


class HealthTests(unittest.TestCase):
    def test_rct_cutoff_formula(self):
        # H = 1, alpha = 2^-20  ->  C = 1 + ceil(20 / 1) = 21
        self.assertEqual(rct_cutoff(1.0, 2.0 ** -20), 21)

    def test_rct_catches_stuck_source(self):
        result = repetition_count_test([42] * 100)
        self.assertFalse(result["passed"])

    def test_apt_catches_collapsed_source(self):
        result = adaptive_proportion_test([1] * 512 + [2] * 512)
        self.assertFalse(result["passed"])


class Extractor(unittest.TestCase):
    def test_rfc5869_test_case_1(self):
        okm = hkdf(salt=bytes.fromhex("000102030405060708090a0b0c"),
                   ikm=b"\x0b" * 22,
                   info=bytes.fromhex("f0f1f2f3f4f5f6f7f8f9"), length=42)
        self.assertEqual(
            okm.hex(),
            "3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
            "34007208d5b887185865")

    def test_condition_is_deterministic_for_same_input(self):
        self.assertEqual(condition(b"abc"), condition(b"abc"))
        self.assertNotEqual(condition(b"abc"), condition(b"abd"))


class Ratchet(unittest.TestCase):
    def test_advance_changes_key_and_counts(self):
        r = KeyRatchet(b"\x01" * 32)
        before = r.current
        r.advance(b"\x02" * 32)
        self.assertNotEqual(before, r.current)
        self.assertEqual(r.t, 1)


class HarvestSmoke(unittest.TestCase):
    def test_harvest_window_shape(self):
        h = harvest(64, 64, 4)
        self.assertEqual(len(h.samples), 128)
        self.assertTrue(all(d >= 0 for d in h.samples))
        self.assertGreater(len(h.raw_bytes()), 0)


if __name__ == "__main__":
    unittest.main()
