# depthvla-lab

Census số học của abstract *Depth-Only Adaptation of a Pretrained
Vision-Language-Action Model via Paired RGB-Depth Images*
([arXiv:2612.44319](https://arxiv.org/abs/2612.44319), Seo, Hwang, Won;
nộp 28/12/2026).

Paper thích ứng encoder thị giác của π₀.₅ bằng cặp ảnh RGB–depth: mỗi
patch depth học tái tạo đặc trưng mà encoder gốc gán cho patch màu
tương ứng, không dùng nhãn hành động, phần ngôn ngữ và hành động giữ
nguyên. Repo này **không chạy hệ gốc**; nó mổ xẻ chính xác những gì
abstract in ra — và những gì abstract không in — bằng phân số chính xác
(`Fraction`), kiểm định McNemar và khoảng Wilson, chỉ dùng thư viện
chuẩn của Python.

## Số liệu gốc trong abstract

- 2.000 lượt mô phỏng ghép cặp: depth **96,3%** vs RGB **96,2%**.
- Một demonstration mỗi task: trung bình **95,1%** trên năm tập con
  demonstration.
- LIBERO-Plus, đổi góc camera là khoảng cách lớn nhất: depth thua RGB
  **8,3 điểm** phần trăm.
- Nhiễu depth tổng hợp mạnh: thêm nhiễu khi huấn luyện nâng success
  **38,0% → 78,1%**.

## Phát hiện chính

1. **Chênh headline là 2 lượt.** 96,3% và 96,2% của 2.000 là 1.926 vs
   1.924 success danh nghĩa; tính cả làm tròn một thập phân, chênh thật
   chỉ có thể là 1–3 lượt. Thất bại danh nghĩa: 74 vs 76.
2. **Không cách ghép cặp nào cho ý nghĩa thống kê.** Cặp bất đồng
   (discordant pairs) không được in; tổng bất đồng tương thích chạy từ
   2 tới 150. Ngay cả cực thuận lợi nhất (b=2, c=0) cũng cho McNemar
   exact p = 0,5; cực xấu nhất (76, 74) cho p ≈ 0,935. CI 95% của chênh
   depth−RGB nằm trong [−0,04; +0,24] điểm ở cực hẹp nhất và
   [−1,10; +1,30] điểm ở cực rộng nhất — tương đương trong biên ~1,3
   điểm thì được, nhưng "depth hơn RGB" thì không.
3. **Một demonstration: rẻ nhưng không miễn phí.** 95,1% thua depth đầy
   đủ 1,2 điểm, nhưng khung thất bại phình gấp 1,32 lần (4,9% vs 3,7%);
   so với RGB gấp 1,29 lần. Trung bình năm tập con không chặn độ phân
   tán: một tập con có thể thấp tới 75,5% mà trung bình vẫn 95,1% nếu
   bốn tập còn lại đạt 100%.
4. **8,3 điểm đổi góc camera không neo được mức độ.** Abstract không in
   success tuyệt đối trên LIBERO-Plus, nên cùng khoảng cách đó tương
   ứng thất bại gấp 3,18 lần nếu RGB ở 96,2%, nhưng chỉ 1,17 lần nếu
   RGB ở 50%.
5. **Huấn luyện nhiễu cứu được nhiều, chưa cứu hết.** 38,0% → 78,1% là
   +40,1 điểm, success gấp 2,06 lần, cắt 64,68% thất bại — nhưng vẫn
   thua depth sạch 18,2 điểm với thất bại gấp 5,92 lần. Số lượt của thí
   nghiệm nhiễu không in; nếu hai nhánh cùng số lượt, mẫu số chung nhỏ
   nhất tương thích cả hai phần trăm là 137 (52/137 và 107/137), các
   mẫu số tròn 50/100 không khớp cả hai.

## Abstract không in

Số task và phân bổ 2.000 lượt theo task; cặp bất đồng; số lượt của thí
nghiệm một-demonstration, nhiễu và LIBERO-Plus; mức success tuyệt đối
trên LIBERO-Plus; loại/mức nhiễu "mạnh"; seed hay khoảng tin cậy; kết
quả robot thật (toàn bộ số trong abstract là mô phỏng).

## Chạy

```bash
python3 -m unittest test_depthvla_lab -v   # 15 test
python3 benchmark.py                       # 6 bảng census
```

## English summary

Arithmetic census of the arXiv:2612.44319 abstract (depth-only
adaptation of a pretrained VLA). The headline 96.3% vs 96.2% over 2,000
matched trials is a nominal 2-trial gap (1–3 allowing rounding); no
discordant-pair split compatible with the printed numbers makes it
statistically significant (best-case McNemar p = 0.5), though the paired
difference CI stays within about ±1.3 points. One-demonstration
adaptation at 95.1% inflates failures 1.32× versus full depth training,
and the five-subset mean permits a worst subset as low as 75.5%. The
8.3-point camera-viewpoint gap has no printed absolute level, so its
failure ratio ranges from 3.18× down to 1.17× depending on the RGB base.
Noise training recovers 38.0% → 78.1% (+40.1 points, 64.68% of failures
cut) yet remains 18.2 points below clean depth. Standard library only;
the original system was not run.
