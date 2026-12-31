"""Census số học abstract Depth-Only VLA Adaptation (arXiv:2612.44319).

Chỉ dùng số liệu in trong abstract chính thức (Seo, Hwang, Won; nộp
28/12/2026): encoder thị giác của pi_0.5 được thích ứng bằng cặp ảnh
RGB-depth, học tái tạo đặc trưng patch RGB từ patch depth, không nhãn
hành động, phần ngôn ngữ/hành động giữ nguyên. 2.000 lượt mô phỏng
ghép cặp: depth 96,3% vs RGB 96,2%. Một demonstration mỗi task: trung
bình 95,1% trên năm tập con demonstration. LIBERO-Plus đổi góc camera:
depth thua RGB 8,3 điểm phần trăm (khoảng cách lớn nhất). Nhiễu depth
tổng hợp mạnh: huấn luyện có nhiễu nâng success 38,0% -> 78,1%.

Abstract không in: số task, phân bổ lượt theo task, cặp bất đồng
(discordant pairs), số lượt của thí nghiệm một-demonstration/nhiễu/
LIBERO-Plus, mức success tuyệt đối ở LIBERO-Plus, loại/mức nhiễu,
seed hay khoảng tin cậy, và không có số robot thật.

Không chạy hệ gốc. Mọi tỉ lệ dùng Fraction chính xác.
"""
from fractions import Fraction
import math

TRIALS = 2000
DEPTH_PCT = Fraction(963, 10)      # 96,3%
RGB_PCT = Fraction(962, 10)        # 96,2%
ONE_DEMO_PCT = Fraction(951, 10)   # 95,1%, trung bình năm tập con
ONE_DEMO_SUBSETS = 5
CAMERA_GAP = Fraction(83, 10)      # depth thua RGB 8,3 điểm
NOISE_BEFORE = Fraction(38)        # 38,0%
NOISE_AFTER = Fraction(781, 10)    # 78,1%


def nominal_counts():
    """Số success danh nghĩa nếu phần trăm là chính xác: 1926 vs 1924."""
    return (int(DEPTH_PCT * TRIALS / 100), int(RGB_PCT * TRIALS / 100))


def rounding_compatible_counts(pct, n=TRIALS):
    """Các tử số nguyên k/n làm tròn một thập phân (half-up) về pct."""
    lo, hi = pct - Fraction(1, 20), pct + Fraction(1, 20)
    return [k for k in range(n + 1) if lo <= Fraction(k * 100, n) < hi]


def discordant_range():
    """Khoảng cặp bất đồng tương thích với số danh nghĩa 1926 vs 1924.

    Gọi b = lượt depth thắng/RGB thua, c = lượt ngược lại. b - c = 2,
    c <= 74 (số lượt depth thua), b <= 76 (số lượt RGB thua), nên
    tổng bất đồng b + c chạy trên các số chẵn từ 2 tới 150. Abstract
    không in b, c nên độ chính xác ghép cặp không xác định được.
    """
    depth_ok, rgb_ok = nominal_counts()
    diff = depth_ok - rgb_ok
    c_max = TRIALS - depth_ok
    return diff, diff + 2 * c_max


def mcnemar_exact_p(b, c):
    """p hai phía chính xác của kiểm định McNemar cho b, c bất đồng."""
    n, k = b + c, min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def mcnemar_p_range():
    """p McNemar ở hai cực ghép cặp: (2, 0) thuận lợi nhất, (76, 74) xấu nhất.

    Ngay cả cực thuận lợi nhất cũng cho p = 0,5: chênh 2 lượt trên
    2.000 không thể có ý nghĩa thống kê theo bất kỳ cách ghép cặp nào
    tương thích với số đã in.
    """
    return mcnemar_exact_p(2, 0), mcnemar_exact_p(76, 74)


def paired_diff_ci(discordant, z=1.96):
    """CI 95% (điểm phần trăm) cho chênh depth-RGB theo số cặp bất đồng."""
    diff = float(DEPTH_PCT - RGB_PCT)
    se = 100 * math.sqrt(discordant - 4 / TRIALS) / TRIALS
    return diff - z * se, diff + z * se


def wilson(k, n, z=1.96):
    """Khoảng Wilson 95% (phần trăm) cho k/n."""
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (centre - half) * 100, (centre + half) * 100


def failure_ratio(new_pct, old_pct):
    """Thất bại của new gấp bao nhiêu lần thất bại của old."""
    return (100 - new_pct) / (100 - old_pct)


def one_demo_worst_subset_floor():
    """Tập con tệ nhất có thể thấp tới đâu khi trung bình năm tập là 95,1%?

    Bốn tập đạt 100% thì tập còn lại chỉ cần 75,5%. Trung bình năm
    tập con không chặn được độ phân tán giữa các lần chọn demonstration.
    """
    return ONE_DEMO_SUBSETS * ONE_DEMO_PCT - (ONE_DEMO_SUBSETS - 1) * 100


def camera_failure_ratio(rgb_pct):
    """Tỉ số thất bại depth/RGB khi đổi góc camera, theo mức RGB giả định.

    Abstract chỉ in khoảng cách 8,3 điểm, không in mức tuyệt đối, nên
    cùng một khoảng cách có thể là thất bại gấp 3,18 lần (nếu RGB ở
    96,2%) hay chỉ 1,17 lần (nếu RGB ở 50%).
    """
    return failure_ratio(rgb_pct - CAMERA_GAP, rgb_pct)


def noise_gain():
    """Huấn luyện có nhiễu: gain điểm, tỉ số success, phần thất bại cắt."""
    gain = NOISE_AFTER - NOISE_BEFORE
    ratio = NOISE_AFTER / NOISE_BEFORE
    cut = ((100 - NOISE_BEFORE) - (100 - NOISE_AFTER)) / (100 - NOISE_BEFORE) * 100
    return gain, ratio, cut


def smallest_denominator(pct):
    """Mẫu số nguyên nhỏ nhất k/n làm tròn một thập phân về pct."""
    lo, hi = pct - Fraction(1, 20), pct + Fraction(1, 20)
    n = 1
    while True:
        for k in range(n + 1):
            if lo <= Fraction(k * 100, n) < hi:
                return k, n
        n += 1


def smallest_common_denominator(pct_a, pct_b, limit=5000):
    """Mẫu số chung nhỏ nhất tương thích với cả hai phần trăm đã in.

    Dùng cho thí nghiệm nhiễu 38,0% -> 78,1% mà abstract không in số
    lượt: nếu hai nhánh dùng cùng số lượt thì mẫu số ít nhất là 137
    (52/137 và 107/137); các mẫu số tròn như 50 hay 100 không khớp cả hai.
    """
    for n in range(1, limit + 1):
        if (rounding_compatible_counts(pct_a, n)
                and rounding_compatible_counts(pct_b, n)):
            return n
    return None
