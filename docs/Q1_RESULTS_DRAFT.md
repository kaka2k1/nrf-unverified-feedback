# Q1 — kết quả mới (BẢN NHÁP, chưa đưa vào paper)

_23/11/2026, Claude. Chỉ CPU (systemd-run, ≤300% CPU, MemoryMax 3G, 1 job/lần). Mọi số dưới đây lấy từ file kết quả
thật; không sửa claim chính của paper ở đây — đây là ghi chú để quyết định cách viết lại (W1)._

## Đã chạy

| Mục | Script | Kết quả |
|---|---|---|
| E4 baseline nhãn nhiễu, testbed tổng hợp (3 learner × 4 điều kiện nhiễu × 20 seed × ρ∈{.02,.05,.1,.25}, + đường cong verified_only 10 điểm) | `q1_e4_cpu.py --setup synth` | `results/q1_e4/synth/raw_results.csv` |
| E4 trên phản hồi thật BFCL (7 LLM, bge-small, 20 seed) | `q1_e4_cpu.py --setup bfcl` | `results/q1_e4/bfcl/raw_results.csv` |
| E5 thống kê (bootstrap CI, exact sign-flip test, Holm, d_z, tỷ giá) | `scripts/q1_stats.py` | `results/q1_e5/{summary,key_comparisons}.md`, `*_comparisons.csv`, `*_exchange_rates.csv` |
| A1 chọn mẫu verify (random / suspicious / strat_ctx / strat_cell), 2 learner × 2 nhiễu × 3 ρ × 20 seed | `q1_a1_cpu.py`, `scripts/q1_a1_stats.py` | `results/q1_a1/summary.md`, `acc_vs_random.csv` |

Baseline mới (`nrf/baselines.py`, đều qua test rò rỉ nhãn — 29 test pass):
- **mace**: MACE (Hovy 2013) bán giám sát, 1 nhãn/mẫu, mẫu verify bị kẹp nhãn; sửa nhãn theo posterior.
- **rgpo_style**: phần độ tin cậy của RGPO = 1 scalar/annotator (trung bình đường chéo confusion Dawid–Skene EM), áp làm
  trọng số. Phần tối ưu policy (GRPO) **không** tái hiện (learner là classifier). Trên BFCL dùng bản one-coin (θ của MACE)
  vì confusion theo vị trí ứng viên không có nghĩa.
- **small_loss**: chọn mẫu loss nhỏ cross-fitted (chia đôi pool chưa verify; model train trên nửa A chấm nửa B), tỉ lệ
  giữ = 1 − ε̂, ε̂ ước lượng trên mẫu đã verify.
- **coteach**: kiểu co-teaching: 2 "peer" là learner trên 2 nửa rời nhau, mỗi bên chọn mẫu loss nhỏ cho bên kia, 2 vòng
  trao đổi. (Với LR, 2 mạng khởi tạo khác nhau sẽ trùng nghiệm nên peer = 2 nửa dữ liệu — là bản chuyển thể, không phải
  co-teaching gốc.)
- Chạy lần đầu trên testbed break-even: **ds_source** (Dawid–Skene), **crowd_seed** (Raykar 2010), **ctx_crowd**
  (DS theo ô nguồn×ngữ cảnh). Trên BFCL bỏ 3 method này (confusion đầy đủ cần không gian nhãn cố định; số ứng viên mỗi câu khác nhau).
- **ROPO: không tái hiện.** ROPO là loss DPO trên cặp preference + lọc theo độ bất định của chính policy; không có bản
  "trung thành" cho classifier chọn tool. Họ phương pháp gần nhất (lọc theo độ tự tin / loss nhỏ của model) đã có:
  conf_filter, small_loss, coteach. Ghi rõ điều này trong paper thay vì gọi một biến thể là "ROPO".

## Phát hiện chính (trung thực)

### 1. E4 — baseline nhãn nhiễu đơn giản ngang hoặc THẮNG Ctx-EB/CA-EB trên testbed tổng hợp với learner embedding

Độ chính xác trung bình 20 seed (%), learner bge-base, nhiễu context 40% (điều kiện làm headline cũ):

| ρ | verified_only | source_prior | DS | Raykar | MACE | RGPO-style | small_loss | **coteach** | Ctx-EB | CA-EB |
|---|---|---|---|---|---|---|---|---|---|---|
| .02 | 79.2 | 80.1 | 79.2 | 83.3 | 78.8 | 79.7 | 83.0 | **85.0** | 81.0 | 83.3 |
| .10 | 83.1 | 83.0 | 82.1 | 84.2 | 81.8 | 82.5 | 85.1 | **86.8** | 85.4 | 85.4 |
| .25 | 87.0 | 86.6 | 85.2 | 86.4 | 85.2 | 86.1 | 87.9 | **88.9** | 88.1 | 87.9 |

- Phương pháp có độ chính xác trung bình cao nhất (không tính oracle) theo ô: learner embedding (32 ô = 2 learner × 4 điều
  kiện × 4 ρ): coteach 18, small_loss 13, rgpo_style 1 — **Ctx-EB/CA-EB 0/32**. TF-IDF (16 ô): rgpo_style 6, source_prior 4,
  **Ctx-EB 3**, small_loss 3. Bảng đầy đủ: `results/q1_e5/summary.md`. CA-EB − coteach (bge-base, ctx 40%,
  ρ=.02) = −1.74 [−2.91, −0.60] điểm, d_z = −0.65, p = 0.010 (chưa hiệu chỉnh), Holm toàn testbed p = 1; Ctx-EB − coteach
  = −3.99 [−5.69, −2.35], Holm-trong-ô p = 0.004. Với bge-small, nhiễu source 40%, ρ=.1: CA-EB − coteach = −2.64
  [−3.58, −1.71], Holm toàn testbed p = 0.022.
- Tỷ giá (verified-only tương đương / ρ) ở ρ=.02, bge-base context 40%: coteach 8.1 [6.2, 10.4], CA-EB 5.3 [3.6, 7.5],
  small_loss 5.0, Raykar 5.3, Ctx-EB 2.4, MACE 0.7, RGPO-style 1.4. Ở ρ=.25 coteach vẫn 1.5–1.8 (CI > 1) với learner
  embedding, CA-EB 0.9–1.3.
- **Ctx-EB chỉ thắng rõ ở learner yếu (TF-IDF) + nhiễu theo ngữ cảnh, ρ ≥ .1**: Ctx-EB − coteach = +2.84 [+2.03, +3.63]
  (ρ=.25, Holm p = 0.011), Ctx-EB − small_loss = +2.61 [+1.69, +3.54] (Holm p = 0.059). Tỷ giá Ctx-EB 3.2 (ρ=.1) — cao
  nhất ở điều kiện này.
- MACE và RGPO-style (1 scalar/annotator) yếu khi nhiễu theo ngữ cảnh với learner embedding (thấp hơn cả source_prior);
  Raykar (dùng model seed làm prior) ≈ CA-EB. DS/MACE với 1 nhãn/mẫu chỉ nhận diện được nhờ mẫu verify.
- Kết luận E4: **không thể claim Ctx-EB/CA-EB là phương pháp tốt nhất**. Câu chuyện "phân tích ngân sách verify" (mục 3
  PLAN_Q1) vẫn đứng: mọi phương pháp dùng pool chưa verify đều có tỷ giá cao ở ρ ≤ 5% và về ~1–1.8 ở ρ = 25%.

### 2. E4 trên phản hồi thật BFCL — mọi phương pháp gần như ngang nhau; coteach tệ nhất

| ρ | verified_only | naive | source_prior | MACE | RGPO-style(one-coin) | small_loss | coteach | Ctx-EB | CA-EB |
|---|---|---|---|---|---|---|---|---|---|
| .02 | 85.2 | 86.2 | 86.4 | 86.4 | 86.2 | 85.8 | 85.1 | 86.5 | 85.8 |
| .05 | 85.7 | 86.2 | 86.5 | 86.6 | 86.3 | 86.0 | 85.5 | 86.4 | 85.9 |
| .10 | 86.7 | 86.2 | 86.6 | 86.4 | 86.4 | 86.1 | 85.7 | 86.5 | 86.1 |
| .25 | 87.9 | 86.2 | 87.0 | 86.8 | 87.0 | 86.6 | 86.6 | 86.9 | 86.5 |

- Ctx-EB − coteach (ρ=.02) = +1.37 [+0.93, +1.75], Holm p = 0.0045 (80 so sánh). Ctx-EB − verified_only (ρ=.02) = +1.33
  [+0.42, +2.22], p = 0.013, Holm p = 0.78. Ở ρ=.25 CA-EB − verified_only = −1.37 [−1.92, −0.82], Holm p = 0.011
  (Ctx-EB −1.03, Holm p = 0.17). Ctx-EB vs source_prior/MACE/RGPO-style: |Δ| ≤ 0.2 điểm.
- Learner bão hoà sớm (đường verified_only 84.8 → 88.2), nhiễu thật 12.9% → các baseline học-nhãn-nhiễu không có chỗ để
  thắng; lọc theo loss làm mất những correction "khó nhưng đúng" (khớp phát hiện cũ về conf_filter).

### 3. E5 — thống kê lại (20 seed, exact sign-flip, Holm toàn testbed)

- Synthetic: 1248 so sánh (2 phương pháp đề xuất × 13 baseline × 48 ô). Ctx-EB > verified_only có ý nghĩa sau Holm ở 30/48
  ô, CA-EB 32/48; không ô nào thua verified_only có ý nghĩa. Headline cũ (CA-EB, bge-base, context 40%, ρ=.02) được xác
  nhận: +4.04 [+2.67, +5.47], d_z = 1.24, Holm p = 0.015. Ở ρ=.25 với learner embedding: không có ý nghĩa (+0.9 [−0.2, +1.9]).
- So với các baseline nhãn nhiễu: Ctx-EB/CA-EB thắng có ý nghĩa (Holm toàn testbed) chủ yếu trước naive, conf_filter,
  self_train, verifier_corrected; trước coteach CA-EB thua 3 ô và Ctx-EB thua 1 ô có ý nghĩa (Holm trong ô: 19 và 12 ô thua).
- Lưu ý phương pháp: với 20 seed, p chính xác nhỏ nhất = 2/2²⁰ ≈ 1.9·10⁻⁶ → Holm trên 1248 phép thử có sàn ≈ 0.0024; Holm
  toàn testbed rất bảo thủ. Báo cả Holm trong ô (`p_holm_cell`) trong CSV.
- **Tái lập:** chạy lại bằng script cũ cho kết quả trùng khớp với TF-IDF và bge-small; bge-base lệch nhỏ (cùng điểm
  trung bình, ±1 điểm ở 694/10320 dòng). **Learner BFCL (LR, C=1000) không tái lập bit-by-bit** — kể cả chạy lại
  `bfcl_breakeven_cpu.py` gốc (501/860 dòng lệch, tối đa 3 điểm, trung bình +0.02). Vì vậy mọi so sánh E4/E5 lấy từ MỘT lần
  chạy tự chứa (mọi method + đường cong verified_only trong cùng run). Số BFCL ở paper 18/11 có thể lệch ~0.1–0.3 điểm
  trung bình nếu chạy lại; cần ghi chú trong paper.

### 4. A1 — chọn mẫu để verify

(`results/q1_a1/summary.md`; bias tính bằng nhãn ẩn SAU khi ước lượng, chỉ để báo cáo.)
- **Verify mẫu "đáng ngờ nhất" (active label cleaning) làm hỏng ước lượng độ tin cậy**: độ chính xác feedback trên mẫu
  verify thấp hơn pool 37–59 điểm → độ tin cậy ước lượng cho mẫu chưa verify lệch −45 đến −72 điểm (source_prior và Ctx-EB;
  random: |bias| ≤ 2 điểm), và độ chính xác learner giảm: Ctx-EB −1.7 đến −11.8 điểm, source_prior tới −13.6 điểm (TF-IDF,
  source 40%, ρ=.05); có ý nghĩa sau Holm (144 phép thử) ở 28/48 so sánh "suspicious vs random". Xác nhận và mạnh hơn kết quả 8 seed cũ (−4.7).
- **Phân tầng theo ngữ cảnh (strat_ctx) hoặc theo ô (strat_cell) không khác random**: mọi |Δ| ≤ 2.1 điểm, không ô nào có ý
  nghĩa sau Holm; bias toàn cục ~0 như random. Sai số theo ô (mae_cell) gần như không đổi (vd. TF-IDF, context 40%, ρ=.1:
  Ctx-EB 23.6 random vs 20.0 strat_cell; nhưng ở ρ=.05 strat_cell 32.3 vs 27.7) — chỉ số này còn chứa nhiễu lấy mẫu
  của ô nhỏ (~13 mẫu/ô), nên không kết luận được.
- Kết luận A1: khuyến nghị thực hành = verify NGẪU NHIÊN (hoặc phân tầng — vô hại), không verify theo độ đáng ngờ nếu dùng mẫu
  verify để ước lượng độ tin cậy.

## Hệ quả cho viết lại (đề xuất, chờ người duyệt)

1. Bỏ hẳn khung "Ctx-EB/CA-EB là phương pháp mới tốt nhất". Trình bày Ctx-EB/CA-EB là các bộ ước lượng trong một nghiên cứu
   ngân sách verify, cạnh tranh với DS/Raykar/small-loss/co-teaching; nói rõ co-teaching-style mạnh hơn trên synthetic với
   learner embedding, còn trên dữ liệu thật mọi method ≈ và verified_only tốt nhất ở ρ=.25.
2. Đường cong tỷ giá theo ρ là đóng góp bền: giữ nguyên xu hướng với mọi họ phương pháp (bảng tỷ giá đủ method:
   `results/q1_e5/synth_exchange_rates.csv`).
3. A1 là phát hiện thực hành mạnh, có ý nghĩa thống kê: "đừng verify mẫu đáng ngờ nhất nếu dùng chúng để ước lượng độ tin cậy".
4. Ý tưởng (chưa chạy, phải đánh giá trên seed MỚI 20–39 để tránh chọn theo test): kết hợp Ctx-EB với độ tự tin cross-fitted
   của learner (thay p_seed bằng loss cross-fitted như small_loss) — vì CA-EB yếu đi chủ yếu do seed model yếu.

## Chưa làm / cần GPU
- E2 (Qwen3-4B/8B) chưa làm. E5 GPU (ρ=.02/.05, Qwen3-0.6B, 5 seed) đã có: xem mục "GPU Qwen3-0.6B ở ρ ∈ {.02, .05}" cuối file. Tiến độ E1 và E3 xem dưới đây.
- A1 chưa chạy trên BFCL thật và learner LLM.

## T_EXP_Q1 — trạng thái thực thi

- **E3 tổng hợp, đã chạy.** `q1_e3_cpu.py` dùng cache bge-small của E4 và bốn lô truy vấn riêng. Mỗi learner dự đoán trước khi nhận phản hồi. Khi nguồn cho nhãn sai và learner cũng sai, trình mô phỏng có xác suất 50% lặp lại dự đoán của learner. CA-EB dùng confidence ghi tại thời điểm dự đoán. Thiết kế dùng seed 0–19, nhiễu context/source mục tiêu 40%, ρ = .02/.05/.1/.25 và đường cong verified-only cùng vòng. Kết quả `results/q1_e3/{raw_results.csv,summary.csv,summary.md,run_meta.json}`. Phản hồi BFCL có sẵn chỉ cung cấp một dự đoán trên mỗi cặp mục–nguồn, thiếu phản hồi có điều kiện theo hành động learner, nên chưa có E3 trên phản hồi thật.
- **E1 MetaTool, đã chạy.** Xem mục E1 bên dưới và [bảng kết quả](../results/q1_e1/summary.md).
- **Kiểm chứng GPU, chưa chạy.** Qwen3-0.6B QLoRA còn chờ RTX 3050 khả dụng, mục tiêu 5 seed ở ρ = .02/.05 và đường cong verified-only theo từng loại nhiễu. Lệnh RTX 3050 đã có trong `docs/tasks/GPU_QUEUE.md` sau E1. Xem `docs/tasks/T_EXP_Q1.report.md`.

### E3 — học online từ phản hồi tổng hợp

Bge-small đóng băng + LR, seed 0–19, bốn vòng 160 mẫu, hai kiểu nhiễu mục tiêu 40%. Đủ 4.800 dòng seed × vòng × điều kiện × ngân sách × phương pháp trong `results/q1_e3/raw_results.csv`. Accuracy, chênh lệch so với verified-only và tỷ giá theo từng vòng có CI bootstrap ghép cặp theo seed, 10.000 lần, trong `results/q1_e3/summary.csv` và `results/q1_e3/summary.md`. CI 95% tính riêng từng ô.

| Vòng 4 | ρ | Phương pháp | Accuracy % [CI 95%] | Δ so với verified_only, điểm % [CI 95%] | Tỷ giá [CI 95%] |
|---|---:|---|---|---|---|
| Context | .02 | co-teaching-style | 80,79 [78,33–83,02] | +4,78 [3,23–6,41] | 4,87× [3,31–6,77] |
| Context | .02 | CA-EB | 79,69 [77,30–81,92] | +3,68 [2,43–5,00] | 3,83× [2,45–5,02] |
| Source | .02 | small-loss | 81,14 [79,42–82,70] | +5,13 [3,23–6,93] | 5,29× [3,53–7,83] |
| Context | .25 | Ctx-EB | 86,53 [84,90–88,00] | +1,47 [0,83–2,11] | 1,45× [1,23–1,76] |
| Source | .25 | co-teaching-style | 86,54 [85,26–87,73] | +1,48 [0,98–2,01] | 1,45× [1,26–1,72] |

Ở ρ=.02, tỷ giá điểm của co-teaching-style (context) tăng từ 2,13× ở vòng 1 lên 4,87× ở vòng 4. Small-loss (source) tăng từ 2,34× lên 5,29×. Hai CI ở vòng 1 đều chứa 1. Theo accuracy trung bình trên 32 ô, co-teaching-style đứng đầu 13 ô, small-loss 9, Ctx-EB 4, CA-EB 3, source_prior 3. Đây là xếp hạng mô tả theo ô. BFCL online chưa có phản hồi lấy theo hành động hiện tại của từng learner.

### E1 — MetaTool Similar Tool Selection (đã chạy)

995 mục, 10 ứng viên/mục, 7 nguồn LLM theo danh sách BFCL. Qwen3-0.6B được dành làm mô hình tham chiếu trong thiết kế BFCL và không thuộc pool. Dùng 8 cụm TF-IDF/K-means từ tên và mô tả công cụ ứng viên để mô tả ngữ cảnh. Bge-small đóng băng, learner chỉ thấy tên công cụ, 20 seed với 300 test, 64 seed sạch và 631 mẫu thích nghi. Chạy đầy đủ các phương pháp áp dụng cho thiết lập BFCL. [Giao thức và kết quả](tasks/T_E1_ANALYSIS.report.md)

- **Độ tin cậy theo ngữ cảnh có bằng chứng danh nghĩa.** Nhiễu là 46,6% với nguồn đồng đều (BFCL 13,1%). Tương tác sau khi xét hai hiệu ứng chính có LR = 62,9, df = 42, p danh nghĩa = 0,0199. Kiểm định χ² giả định độc lập giữa các dự đoán trên cùng mục. [Bảng nguồn × ngữ cảnh](../results/q1_e1/source_context.md)
- **Xu hướng tỷ giá lặp lại ở ước lượng điểm.** Tại ρ = .02/.05/.25, Ctx-EB đạt 4,06×/9,00×/1,80× và CA-EB đạt 1,68×/7,20×/0,70×. Cả sáu CI 95% chứa 1. Đường verified-only tăng từ 45,82% lên 47,22% giữa ρ = 0 và 1, nên chênh lệch accuracy nhỏ có thể tạo tỷ giá lớn. Tại ρ = .05, Ctx-EB hơn verified-only 0,48 điểm [−0,08, +1,02], Holm p = 1. [Tỷ giá và CI](../results/q1_e1/summary.md)
- **Một số baseline nhãn nhiễu cạnh tranh với Ctx-EB.** MACE và RGPO-style cao hơn Ctx-EB về accuracy trung bình tại 2% và 5%. Co-teaching-style thấp hơn Ctx-EB ở mọi ngân sách. Ở 25%, Ctx-EB cao hơn cả bốn baseline nhãn nhiễu (MACE, RGPO-style, small-loss, co-teaching-style). Sau Holm, không có chênh lệch có ý nghĩa trong 80 phép thử. Kết quả mô tả này lặp lại tính cạnh tranh của một số baseline và chưa xác lập thứ hạng chung. [So sánh ghép cặp](../results/q1_e1/comparisons.csv)


## GPU Qwen3-0.6B ở ρ ∈ {.02, .05} (24/11/2026, Claude)

Nguồn: `results/q1_gpu/{context,source}/{ρ}/results.jsonl` (learner QLoRA 4-bit, RTX 3050 cục bộ, nhiễu 40%, seed 0–4; `source/0.oom_partial` không dùng). Tổng hợp: `scripts/q1_gpu_analyze.py` → `results/q1_gpu/summary.{md,csv}`, `curves.csv`, `e5_embedding_compare.csv`, `e5_monotonicity.csv`. **Chỉ 5 seed: CI rất rộng; kiểm định sign-flip chính xác không thể cho p < 0,0625.**

- **Không phương pháp nào vượt verified-only ở cùng ρ.** Δ điểm ước lượng: CA-EB −2,8/−2,1 (ngữ cảnh), −2,5/−2,7 (nguồn); Ctx-EB −3,7/−4,0 và −6,9/−5,6; source prior −12,5/−3,8 và −7,4/−4,8 (ρ = .02/.05). Mọi điểm ước lượng đều dưới mức verified-only ở ρ = 0 (86,5%).
- **Tỷ giá không xác định (n.i.)** cho mọi phương pháp: nghịch đảo đường verified-only chỉ có nghĩa khi acc_M > acc_V(0). Khi đó việc kẹp về 0 sẽ cho tỷ giá 0 giả — nên script ghi "không xác định" thay vì 0. Đường verified-only phẳng (86,5% ở ρ = 0; 89,6% / 90,2% ở ρ = 0,25), nên dù có đo được thì CI cũng rất rộng.
- **Đường verified-only không đơn điệu** ở nhiều ρ (ví dụ ngữ cảnh: ρ = .05 86,7 < ρ = .02 87,4; ρ = .5, 1 đều thấp hơn ρ = .25). Script dùng running max (như `analyze_breakeven.py`) và ghi rõ các điểm dip.
- **So với learner embedding (E5, 20 seed, nhiễu 40%, cùng ρ):** "learner mạnh hơn → tỷ giá thấp hơn" **đúng với Ctx-EB và source prior** ở cả 8 cấu hình (2 nhiễu × 2 ρ × 2 phương pháp), theo thứ tự TF-IDF < bge-small < bge-base theo acc verified. **Không đúng với CA-EB**: tỷ giá 4,75 → 4,87 → 5,30 (ngữ cảnh, ρ = .02) và không đơn điệu trong 4/4 cấu hình. Qwen3-0.6B (mạnh hơn bge-base) không đo được tỷ giá nên không đặt được vào thứ tự; kết quả chỉ phù hợp chiều "mạnh hơn → thấp hơn" nhưng không phải phép đo.
- **Hệ quả cho paper** (đã cập nhật): abstract (mục 3), intro (mục "Weaker learners gain more"), conclusion, highlight 2, limitations. Bảng: `paper_q1/tables/gpu_lowrho.tex` (sinh bởi `make_q1_tables.py`). Chi tiết kiểm tra: `docs/tasks/PAPER_AUDIT.md` mục 12.

## T_NRF_V2_EXP — lưới CPU và GPU pending

### WP1 — Estimator kết hợp Ctx-EB và small-loss

`ctx_eb_smallloss` dùng xác suất learner gán cho nhãn phản hồi và prior đúng/sai theo nguồn × ngữ cảnh của Ctx-EB. Mỗi tín hiệu được tính ngoài fold. Calibrator logistic chỉ dùng mẫu đã kiểm tra. Thiết kế được đăng ký trước ở `STATUS.md` và dùng chung trên mọi lưới. Mỗi ô có 20 seed ghép cặp (20–39, tương ứng 1020–1039 cho generator synthetic), với ρ = 2%, 5%, 10%, 25%. Mỗi ô so với baseline đạt accuracy trung bình cao nhất trong nhóm có thể triển khai. CI 95% bootstrap theo seed áp dụng riêng cho từng so sánh. Holm hiệu chỉnh các kiểm định sign-flip chính xác cho mọi cặp hybrid–baseline trong từng lưới.

| Lưới | Ô | Hybrid dẫn / hòa / thua về trung bình | Thắng / thua sau Holm | Tệp đối chiếu từng ô |
|---|---:|---:|---:|---|
| Tổng hợp K=4 | 48 | 20 / 0 / 28 | 0 / 0 | `results/v2_synth_k4/hybrid_vs_best.csv` |
| Tổng hợp K=16 | 48 | 20 / 1 / 27 | 0 / 0 | `results/v2_synth_k16/hybrid_vs_best.csv` |
| BFCL | 4 | 0 / 0 / 4 | 0 / 1 | `results/v2_bfcl/hybrid_vs_best.csv` |
| MetaTool | 12 | 0 / 0 / 12 | 0 / 0 | `results/v2_metatool/hybrid_vs_best.csv` |

So sánh tại ρ = 2% trong cấu hình context 40%, bge-base (synthetic), và bge-small (hai tác vụ thật).

| Lưới | Hybrid accuracy % | Baseline mạnh nhất | Baseline accuracy % | Δ điểm % [95% CI] | Holm p |
|---|---:|---|---:|---:|---:|
| Tổng hợp K=4 | 83.44 | `ctx_crowd` | 84.15 | -0.71 [-2.07, +0.56] | 1 |
| Tổng hợp K=16 | 85.43 | `small_loss` | 87.21 | -1.78 [-4.27, +0.40] | 1 |
| BFCL | 86.62 | `verifier_corrected` | 87.23 | -0.62 [-0.95, -0.30] | 0.1032 |
| MetaTool | 45.58 | `mace` | 46.42 | -0.83 [-1.42, -0.22] | 1 |

Trên BFCL ở ρ=.05, chênh lệch hybrid trừ Ctx-EB là −0.80 điểm phần trăm (CI 95% [−1.18, −0.42], Holm p=0.04614).

Các thư mục `results/v2_synth_k4/`, `results/v2_synth_k16/`, `results/v2_bfcl/` và `results/v2_metatool/` lưu `raw_results.csv`, `accuracy.csv` (trung bình và CI), `hybrid_comparisons.csv` (tất cả đối chiếu) và `summary.md`. Baseline oracle là mốc tham chiếu, được loại khỏi xếp hạng.

### WP2 — Mở rộng số nhãn và nguồn phản hồi

WP2a đã chạy cho K=4 và 16 với 20 seed, ba learner, bốn điều kiện nhiễu, toàn bộ phương pháp E4 và hybrid. Đường verified-only có 10 ngân sách. K=16 thêm 12 hành động, giữ số mẫu 80/640/500. Tỷ giá và CI toàn lưới nằm trong `results/v2_synth_k{4,16}/exchange_rates.csv`. Giá trị ∞ biểu thị vượt đầu trên của đường tham chiếu. Mức 0 biểu thị accuracy bằng hoặc thấp hơn đầu dưới. Hành động mới có ít biến thể diễn đạt hơn bốn hành động gốc, nên thiết kế này đồng thời thay đổi số nhãn và tập câu.

Đối chiếu cùng learner bge-base và nhiễu context 40%. Accuracy và tỷ giá của hybrid có CI 95% bootstrap theo seed.

| ρ | K=4 accuracy % [95% CI] | K=4 tỷ giá [95% CI] | K=16 accuracy % [95% CI] | K=16 tỷ giá [95% CI] |
|---:|---|---|---|---|
| 0.02 | 83.44 [81.69, 85.14] | 5.49 [3.66, 7.98] | 85.43 [83.05, 87.42] | 11.13 [8.69, 14.57] |
| 0.05 | 84.74 [83.33, 86.18] | 3.10 [2.35, 4.04] | 89.18 [88.25, 90.09] | 7.27 [6.43, 8.38] |
| 0.1 | 85.89 [84.58, 87.28] | 2.10 [1.59, 2.46] | 90.14 [89.38, 90.90] | 4.27 [3.85, 4.66] |
| 0.25 | 88.25 [86.96, 89.55] | 1.52 [1.28, 1.85] | 91.99 [91.36, 92.63] | 2.30 [2.18, 2.42] |

WP2b còn chờ hai tệp annotation Qwen3-8B. Sau khi đủ ID và xác suất hợp lệ, script CPU chạy BFCL và MetaTool với hai hỗn hợp, tám nguồn đồng đều và Qwen3-8B chiếm khoảng 50%. Hai hỗn hợp giữ nguyên chia tập và mặt nạ kiểm chứng theo seed. Checkpoint 4-bit công khai dùng giấy phép Apache-2.0. [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B), [checkpoint bitsandbytes](https://huggingface.co/unsloth/Qwen3-8B-bnb-4bit).

### WP3 — QLoRA và DPO

WP3a có 46/160 block seed–điều kiện hợp lệ, trong đó 46 block từ file lưu trước đó. Hồ sơ nguồn và bootstrap CI 95% ở `results/v2_wp3a/`. Bốn phương pháp chung là verified-only, source prior, Ctx-EB và CA-EB. Cần thận trọng khi gộp seed lưu trữ T4 với seed mới RTX 3050 vì phần cứng và môi trường có thể ảnh hưởng số đo.

Trong hồ sơ WP3a lưu trước cho Qwen3-0.6B ở nhiễu context 40%, ρ=.02 và 5 seed, CA-EB đạt 84.68 [80.76, 88.32]% và chênh -2.76 [-5.16, -0.84] điểm phần trăm so với verified-only, Holm p=1.

Hàng đợi có ghi chú của Claude về việc chuyển WP3a, WP2b và WP3b sang RTX 3060 ngoài máy local. Các lượt đó nằm ngoài giới hạn T_NRF_V2_EXP và được giữ riêng. WP3c đã bắt đầu cục bộ trước khi chốt cách giữ nhãn gốc trong nhánh naive. Lúc chốt báo cáo, 5 block ρ=.05 đã có đủ sáu phương pháp trong log cục bộ và được giữ làm pilot vì thiếu mã giao thức. Lưới WP3c chỉ gộp kết quả RTX 3050 có `pair_label_protocol=method_labels_v1`. Xem `results/v2_wp3c/queue_run.log` và `docs/tasks/GPU_QUEUE.md`.

WP3b đã chuẩn bị Qwen3-4B NF4, batch 1, gradient checkpointing, nhiễu context 40%, ρ=.05/.25, 5 seed. WP3c đã chuẩn bị DPO với cùng hai ngân sách và 5 seed, reference là seed policy cố định. Cặp ghép nhãn huấn luyện của từng phương pháp với dự đoán khác nhãn của seed policy. Naive giữ nhãn phản hồi gốc. Các phương pháp còn lại dùng nhãn verifier trên mẫu đã kiểm tra. Cặp verified có trọng số 1. Hai nhánh small-loss và hybrid dùng TF-IDF phụ trợ để tạo điểm ngoài fold. DPO dùng β=.1. Smoke CPU qua sáu phương pháp DPO, SFT và chấm hai mẫu mỗi benchmark, xem `results/v2_gpu_smoke/`. Các smoke dùng Qwen3 một lớp khởi tạo ngẫu nhiên, nên chỉ xác nhận đường chạy kỹ thuật.

### WP4 — MetaTool và phân tích gộp

TF-IDF, bge-small và bge-base đều chạy đủ 20 seed trên MetaTool. Learner chỉ dùng tên tool. TF-IDF tách snake_case/camelCase và fit từ văn bản seed/adapt. MetaTool giữ cách chia theo item của E4, vì vậy các item thuộc cùng nhóm ứng viên có thể xuất hiện ở nhiều split. So sánh từng learner dùng bootstrap CI 95% và Holm ở `results/v2_meta/metatool_differences.csv`.

Accuracy verified-only ở ρ=.02, MetaTool, theo 20 seed.

| Learner | Accuracy % [95% CI] |
|---|---:|
| tfidf | 30.48 [29.45, 31.52] |
| bge_small | 45.67 [44.53, 46.75] |
| bge_base | 49.37 [48.23, 50.48] |

DerSimonian–Laird gộp chênh lệch accuracy theo seed của BFCL và MetaTool (bge-small). Có **3/48** đối chiếu qua Holm. CI 95% Wald áp dụng riêng cho từng ước lượng. Chỉ hai tác vụ đóng góp vào ước lượng độ dị biệt và CI có điều kiện theo hai bộ dữ liệu. Synthetic được báo riêng theo K, kiểu nhiễu và learner.

| ρ | Phương pháp | Δ gộp điểm % [95% CI] | Holm p |
|---:|---|---|---:|
| 0.02 | `ctx_eb_smallloss` | +0.23 [-0.46, +0.93] | 1 |
| 0.05 | `ctx_eb_smallloss` | +0.19 [-0.46, +0.84] | 1 |
| 0.1 | `conf_filter` | -0.59 [-0.91, -0.26] | 0.02225 |
| 0.1 | `ctx_eb_smallloss` | -0.06 [-0.59, +0.48] | 1 |
| 0.1 | `rgpo_style` | +0.55 [+0.22, +0.88] | 0.0471 |
| 0.25 | `ctx_eb_smallloss` | -0.46 [-1.01, +0.09] | 1 |
| 0.25 | `self_train` | -0.83 [-1.20, -0.45] | 0.0007401 |

Các hàng trên gồm mọi đối chiếu qua Holm và hybrid ở cả bốn ngân sách. Đầy đủ ước lượng, τ², CI và p trong `results/v2_meta/pooled.csv` và `results/v2_meta/summary.md`.
