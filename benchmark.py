"""In các bảng census từ số liệu abstract arXiv:2612.44319."""
from fractions import Fraction

import depthvla_lab as lab


def main():
    depth_ok, rgb_ok = lab.nominal_counts()
    print("== 1. Ghép cặp 2.000 lượt: depth 96,3% vs RGB 96,2% ==")
    print(f"success danh nghĩa: depth {depth_ok}, RGB {rgb_ok}, "
          f"chênh {depth_ok - rgb_ok} lượt")
    print(f"tử số tương thích làm tròn: depth "
          f"{lab.rounding_compatible_counts(lab.DEPTH_PCT)}, RGB "
          f"{lab.rounding_compatible_counts(lab.RGB_PCT)} "
          f"(chênh thật có thể 1-3 lượt)")
    print(f"thất bại danh nghĩa: depth {2000 - depth_ok}, "
          f"RGB {2000 - rgb_ok}")
    for name, k in (("depth", depth_ok), ("RGB", rgb_ok)):
        lo, hi = lab.wilson(k, lab.TRIALS)
        print(f"Wilson 95% {name}: [{lo:.2f}; {hi:.2f}]%")

    print("\n== 2. Cặp bất đồng không in: ý nghĩa thống kê bị chặn ==")
    lo_d, hi_d = lab.discordant_range()
    print(f"tổng cặp bất đồng tương thích: số chẵn {lo_d}..{hi_d}")
    best, worst = lab.mcnemar_p_range()
    print(f"McNemar exact p: thuận lợi nhất (2,0) p={best:.3f}, "
          f"xấu nhất (76,74) p={worst:.3f}")
    for d in (2, 50, 100, 150):
        lo, hi = lab.paired_diff_ci(d)
        print(f"  bất đồng={d:3d}: CI95 chênh depth-RGB "
              f"[{lo:+.2f}; {hi:+.2f}] điểm")

    print("\n== 3. Một demonstration mỗi task: 95,1% trung bình 5 tập con ==")
    ratio = lab.failure_ratio(lab.ONE_DEMO_PCT, lab.DEPTH_PCT)
    print(f"thua depth đầy đủ {float(lab.DEPTH_PCT - lab.ONE_DEMO_PCT):.1f} "
          f"điểm, thất bại gấp {float(ratio):.3f} lần (4,9% vs 3,7%)")
    ratio_rgb = lab.failure_ratio(lab.ONE_DEMO_PCT, lab.RGB_PCT)
    print(f"thua RGB {float(lab.RGB_PCT - lab.ONE_DEMO_PCT):.1f} điểm, "
          f"thất bại gấp {float(ratio_rgb):.3f} lần")
    print(f"tập con tệ nhất có thể thấp tới "
          f"{float(lab.one_demo_worst_subset_floor()):.1f}% mà trung bình "
          f"vẫn 95,1% (bốn tập 100%)")
    print(f"mẫu số nguyên nhỏ nhất của 95,1%: "
          f"{lab.smallest_denominator(lab.ONE_DEMO_PCT)}")

    print("\n== 4. Đổi góc camera LIBERO-Plus: thua 8,3 điểm, mức tuyệt đối không in ==")
    for rgb in (Fraction(962, 10), Fraction(90), Fraction(80),
                Fraction(70), Fraction(50)):
        depth = rgb - lab.CAMERA_GAP
        print(f"  nếu RGB={float(rgb):.1f}% thì depth={float(depth):.1f}%, "
              f"thất bại gấp {float(lab.camera_failure_ratio(rgb)):.2f} lần")

    print("\n== 5. Nhiễu depth mạnh: huấn luyện có nhiễu 38,0% -> 78,1% ==")
    gain, ratio, cut = lab.noise_gain()
    print(f"gain +{float(gain):.1f} điểm, success gấp {float(ratio):.3f} lần, "
          f"cắt {float(cut):.2f}% thất bại")
    residual = lab.failure_ratio(lab.NOISE_AFTER, lab.DEPTH_PCT)
    print(f"vẫn thua depth sạch {float(lab.DEPTH_PCT - lab.NOISE_AFTER):.1f} "
          f"điểm, thất bại gấp {float(residual):.2f} lần")
    print(f"mẫu số chung nhỏ nhất cho 38,0 và 78,1: "
          f"{lab.smallest_common_denominator(lab.NOISE_BEFORE, lab.NOISE_AFTER)}"
          f" (52/137 và 107/137); 50/100 không khớp cả hai")

    print("\n== 6. Những gì abstract không in ==")
    print("số task + phân bổ 2.000 lượt theo task; cặp bất đồng; số lượt")
    print("một-demonstration/nhiễu/LIBERO-Plus; mức tuyệt đối LIBERO-Plus;")
    print("loại/mức nhiễu; seed/CI; kết quả robot thật (chỉ mô phỏng).")


if __name__ == "__main__":
    main()
