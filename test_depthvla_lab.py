"""Test cho census depthvla_lab — chỉ kiểm số học từ abstract."""
import unittest
from fractions import Fraction

import depthvla_lab as lab


class TestDepthVlaLab(unittest.TestCase):
    def test_nominal_counts(self):
        self.assertEqual(lab.nominal_counts(), (1926, 1924))

    def test_rounding_compatible_counts(self):
        # 1925/2000 = 96,25% làm tròn half-up thành 96,3%.
        self.assertEqual(lab.rounding_compatible_counts(lab.DEPTH_PCT),
                         [1925, 1926])
        self.assertEqual(lab.rounding_compatible_counts(lab.RGB_PCT),
                         [1923, 1924])

    def test_diff_could_be_one_to_three_trials(self):
        depth = lab.rounding_compatible_counts(lab.DEPTH_PCT)
        rgb = lab.rounding_compatible_counts(lab.RGB_PCT)
        diffs = {d - r for d in depth for r in rgb}
        self.assertEqual(diffs, {1, 2, 3})

    def test_discordant_range(self):
        self.assertEqual(lab.discordant_range(), (2, 150))

    def test_mcnemar_never_significant(self):
        best, worst = lab.mcnemar_p_range()
        self.assertAlmostEqual(best, 0.5)
        self.assertGreater(worst, 0.9)

    def test_paired_ci_widest(self):
        lo, hi = lab.paired_diff_ci(150)
        self.assertAlmostEqual(lo, -1.10, places=2)
        self.assertAlmostEqual(hi, 1.30, places=2)

    def test_paired_ci_narrowest(self):
        lo, hi = lab.paired_diff_ci(2)
        self.assertAlmostEqual(lo, -0.04, places=2)
        self.assertAlmostEqual(hi, 0.24, places=2)

    def test_wilson_intervals_overlap(self):
        d_lo, d_hi = lab.wilson(1926, 2000)
        r_lo, r_hi = lab.wilson(1924, 2000)
        self.assertAlmostEqual(d_lo, 95.38, places=2)
        self.assertAlmostEqual(d_hi, 97.04, places=2)
        self.assertLess(r_lo, d_hi)
        self.assertLess(d_lo, r_hi)

    def test_one_demo_failure_inflation(self):
        # 95,1% so với depth đầy đủ 96,3%: thất bại 4,9% vs 3,7%.
        ratio = lab.failure_ratio(lab.ONE_DEMO_PCT, lab.DEPTH_PCT)
        self.assertEqual(ratio, Fraction(49, 37))
        self.assertAlmostEqual(float(ratio), 1.324, places=3)

    def test_one_demo_worst_subset_floor(self):
        self.assertEqual(lab.one_demo_worst_subset_floor(),
                         Fraction(151, 2))  # 75,5%

    def test_camera_failure_ratio_depends_on_level(self):
        self.assertAlmostEqual(
            float(lab.camera_failure_ratio(Fraction(962, 10))), 3.18,
            places=2)
        self.assertAlmostEqual(
            float(lab.camera_failure_ratio(Fraction(50))), 1.17, places=2)

    def test_noise_gain(self):
        gain, ratio, cut = lab.noise_gain()
        self.assertEqual(gain, Fraction(401, 10))       # +40,1 điểm
        self.assertAlmostEqual(float(ratio), 2.055, places=3)
        self.assertAlmostEqual(float(cut), 64.68, places=2)

    def test_noise_residual_vs_clean(self):
        # Sau huấn luyện nhiễu vẫn thua depth sạch 96,3% tới 18,2 điểm,
        # thất bại gấp khoảng 5,92 lần.
        self.assertEqual(lab.DEPTH_PCT - lab.NOISE_AFTER,
                         Fraction(182, 10))
        ratio = lab.failure_ratio(lab.NOISE_AFTER, lab.DEPTH_PCT)
        self.assertAlmostEqual(float(ratio), 5.92, places=2)

    def test_smallest_denominators(self):
        self.assertEqual(lab.smallest_denominator(lab.ONE_DEMO_PCT), (39, 41))
        self.assertEqual(lab.smallest_denominator(lab.NOISE_AFTER), (25, 32))
        self.assertEqual(lab.smallest_denominator(lab.NOISE_BEFORE), (19, 50))

    def test_noise_common_denominator(self):
        self.assertEqual(
            lab.smallest_common_denominator(lab.NOISE_BEFORE,
                                            lab.NOISE_AFTER), 137)


if __name__ == "__main__":
    unittest.main()
