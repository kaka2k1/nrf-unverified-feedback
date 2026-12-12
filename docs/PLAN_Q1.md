# Kế hoạch đưa NRF lên tạp chí Q1

_Tạo: 20/11/2026 (Claude). File làm việc chung cho Claude và Codex: ai làm mục nào thì đánh `[x]`, ghi ngày, ghi đường dẫn kết quả. Kết quả thật vẫn ghi vào `REPORT.md`/`STATUS.md` như quy ước của project._

**Đề xuất:** viết lại NRF thành bài phân tích "khi nào phản hồi chưa kiểm tra có giá trị", bổ sung thí nghiệm trong khoảng 12 tuần, nộp tạp chí Q1 cuối tháng 2/2027. Chọn tạp chí và hướng đi là việc **anh Than quyết**.

## 1. Hiện trạng

Bản thảo 15 trang đã đủ các phần: `paper/main.pdf`, tên "Trust Before Learning: When Does Context-Aware Reliability Help Small Agents Learn from Noisy Corrective Feedback?".

| Hạng mục | Đã có |
|---|---|
| Testbed | Bộ tổng hợp 3 kiểu nhiễu; bộ phản hồi thật: 7 LLM (0,36–3,8B) sửa câu trả lời cho 1.250 bài BFCL |
| Phương pháp | Ctx-EB (độ tin cậy theo nguồn × ngữ cảnh, shrinkage bằng empirical Bayes), CA-EB (Ctx-EB + độ tự tin của model) |
| Learner | Bag-of-words, bge-small/base (đóng băng + LR), Qwen3-0.6B/1.7B QLoRA |
| Kết quả mạnh | Độ chính xác của một nguồn lệch 13–49 điểm giữa các loại tool. Ở ρ = 2%, phản hồi chưa kiểm tra đáng giá 5,3 lần (+4,0 ± 1,4 điểm so với verified_only) |
| Kết quả yếu | Ở ρ = 10–25% không phương pháp nào hơn verified_only có ý nghĩa. Trên phản hồi thật, các bộ ước lượng lệch nhau khoảng 1 điểm |
| Phát hiện phụ | Lọc theo độ tự tin không học được quy ước của tổ chức (77,5% so với 91,4%). Kiểm tra những phản hồi trông đáng ngờ nhất làm lệch ước lượng độ tin cậy (khoảng −5 điểm) |

Số liệu và nguồn: `results/breakeven.md`, `REPORT.md`, `paper/sections/results.tex`.

## 2. Khoảng trống so với chuẩn Q1

Với kết quả hiện tại, reviewer Q1 nhiều khả năng từ chối vì phương pháp không thắng baseline đơn giản ở chế độ thực tế.

| Khoảng trống | Reviewer sẽ hỏi | Cách lấp (mục 4) |
|---|---|---|
| Đóng góp phương pháp yếu | "Ctx-EB/CA-EB hơn gì verified_only?" | Định vị lại thành bài phân tích ngân sách kiểm tra (mục 3) |
| Một tác vụ | "Kết luận có khái quát ngoài BFCL không?" | E1: thêm 1–2 tác vụ |
| Model nhỏ | "Còn đúng với model 4–8B không?" | E2: Qwen3-4B/8B |
| Chỉ học một lượt (offline) | "Trong vòng học online nhiều lượt thì sao?" | E3: vòng online 3–5 lượt |
| Thiếu baseline nhãn nhiễu | "So với Dawid–Skene, co-teaching, RGPO, ROPO?" | E4 |
| Chưa có lý thuyết | "Vì sao tỷ giá giảm theo ρ?" | T1 |
| Kiểm định thống kê | "Bao nhiêu seed, CI thế nào, so sánh nhiều lần?" | E5 |

## 3. Định vị lại đóng góp

Câu chuyện mới (khớp với số đang có, không cần phương pháp "thắng mọi nơi"):

1. **Độ tin cậy của phản hồi phụ thuộc ngữ cảnh** (bằng chứng trên phản hồi thật của 7 LLM).
2. **Giá trị của phản hồi chưa kiểm tra là một hàm của ngân sách kiểm tra ρ**, đo bằng "tỷ giá" (số mẫu đã kiểm tra tương đương). Rất cao khi ρ ≤ 5%, về hoà vốn ở 10–25%, âm trên dữ liệu thật ở 25%.
3. **Learner càng mạnh thì tỷ giá càng thấp** với các phương pháp không dùng độ tự tin.
4. **Quy tắc thực hành:** chọn chiến lược theo (ρ, độ mạnh learner, cấu trúc nhiễu), kèm cảnh báo về lọc theo độ tự tin và về chọn mẫu để kiểm tra.
5. **Testbed mở**, có kiểm tra rò rỉ nhãn.

Tiêu đề gợi ý: "When Is Unverified Feedback Worth Verifying? A Budget-Aware Study of Learning from Noisy Corrections for Small Tool-Using Agents".

## 4. Thí nghiệm và nội dung cần bổ sung

Ưu tiên: P0 = bắt buộc trước khi nộp, P1 = nên có, P2 = nếu kịp.

- [x] **E1 (P0) Thêm tác vụ.** MetaTool Similar Tool Selection hoàn tất 8 tệp chú thích, 7 nguồn feedback và E4/E5 CPU (20 seed, ρ = .02/.05/.10/.25). MetaTool đáp ứng mục tiêu thêm ít nhất một tác vụ ngoài BFCL. Bảng tỷ giá và CI → `results/q1_e1/summary.md`. Báo cáo → `docs/tasks/T_E1_ANALYSIS.report.md`.
- [ ] **E2 (P0) Model lớn hơn.** Qwen3-4B và nếu kịp 8B, QLoRA trên máy wisdom1 (RTX 3060 12 GB, xem `kaggle_comps/WISDOM_TUNNEL.md`; máy đang có pipeline QLoRA chạy được). Mục tiêu: kiểm tra phát hiện "learner mạnh hơn thì tỷ giá thấp hơn".
- [x] **E3 (P1) Vòng học online.** _(23/11, tổng hợp CPU hoàn tất, 4 vòng × 20 seed → `results/q1_e3/summary.md`. BFCL tùy chọn chưa chạy.)_ 3–5 lượt: agent trả lời → nhận phản hồi → ước lượng độ tin cậy → train lại. So verified_only, source_prior, Ctx-EB, CA-EB theo lượt. Gắn với OpenClaw-RL (động cơ của bài).
- [x] **E4 (P0) Baseline nhãn nhiễu.** _(23/11, CPU: DS, Raykar, ctx-DS, MACE, RGPO-style, small-loss, co-teaching-style trên synthetic + BFCL, 20 seed → `results/q1_e4/`, `docs/Q1_RESULTS_DRAFT.md`; ROPO không tái hiện được trung thành — lý do ở draft; phần GPU chưa làm)_ Dawid–Skene/MACE (gộp nhiều nguồn), co-teaching hoặc small-loss selection, và RGPO/ROPO nếu có code. Chạy trên cùng testbed và cùng ρ.
- [~] **E5 (P0) Thống kê.** _(23/11: phần CPU XONG — 20 seed, bootstrap CI, exact sign-flip, Holm, d_z → `results/q1_e5/`; phần GPU 5 seed ρ=.02/.05 XONG 24/11 → `results/q1_gpu/summary.md`; ρ≥.10 có sẵn từ Kaggle)_ Ít nhất 20 seed cho CPU, 5 seed cho GPU; CI bootstrap; hiệu chỉnh so sánh nhiều lần (Holm); báo kích thước hiệu ứng.
- [x] **T1 (P1) Lý thuyết.** _(23/11, mệnh đề MSE hữu hạn mẫu, tính đơn điệu khi biết độ tin cậy, giới hạn và phản ví dụ cho plug-in. Đã kiểm tra Monte Carlo và bàn giao LaTeX → `docs/theory/T1_proof.md`, `docs/tasks/T_THEORY_Q1.report.md`.)_
- [x] **A1 (P1) Ablation chọn mẫu kiểm tra.** _(23/11, CPU 20 seed → `results/q1_a1/summary.md`; chưa làm trên BFCL/LLM)_ Ngẫu nhiên, đáng ngờ nhất, phân tầng theo ngữ cảnh; đo độ lệch ước lượng độ tin cậy.
- [x] **W1 (P0) Viết lại.** _(23/11, agy, bản thảo mới hoàn chỉnh trong `paper_q1/`, 32 trang `elsarticle`, biên dịch tectonic không lỗi, `paper_q1.zip` tự chứa 29 file; bảng/hình sinh tự động từ kết quả thật; các phần E1/E2 GPU pending đánh dấu rõ ràng bằng `\pending{...}`)_
- [ ] **W2 (P1) Phát hành.** Code + dữ liệu phản hồi thật (license của BFCL và các LLM nguồn), README tái lập.

## 5. Lộ trình và tạp chí đích

| Tuần | Thời gian | Việc |
|---|---|---|
| 1–2 | 23/11 – 06/12 | Chốt định vị (mục 3). E4 baseline trên testbed sẵn có. E5 thống kê lại số cũ |
| 3–5 | 07/12 – 27/12 | E1: sinh phản hồi cho tác vụ mới, chạy đường cong tỷ giá |
| 5–7 | 21/12 – 10/01 | E2 trên wisdom1 (4B, rồi 8B). A1 |
| 7–9 | 11/01 – 31/01 | E3 vòng online. T1 lý thuyết |
| 10–11 | 01/02 – 14/02 | W1 viết lại toàn bài, hình và bảng mới |
| 12 | 15/02 – 28/02 | Đọc chéo nội bộ, W2, nộp |

Tạp chí đích gợi ý (Q1, nhận nghiên cứu thực nghiệm về học máy; cần kiểm tra lại phạm vi, giới hạn trang và phí trên trang tạp chí trước khi chọn):

| Tạp chí | Phù hợp vì |
|---|---|
| Neural Networks | Nhận bài phân tích thực nghiệm kèm lý thuyết nhẹ |
| Knowledge-Based Systems | Hợp chủ đề học từ phản hồi nhiễu, hệ agent |
| Expert Systems with Applications | Hướng ứng dụng, chấp nhận testbed và quy tắc thực hành |
| Information Sciences | Nếu phần lý thuyết T1 mạnh |
| IEEE TNNLS | Khó nhất; chỉ nên nhắm nếu E1–E3 và T1 đều có kết quả rõ |

Phương án song song: nộp bản rút gọn hiện tại vào một workshop về agent hoặc data-centric ML để lấy phản hồi sớm, nếu luật của tạp chí đích cho phép (thường cho phép workshop không có kỷ yếu).

## 6. Tài nguyên, rủi ro và việc cần anh Than quyết

**Tài nguyên:**
- **GPU:** máy wisdom1 (RTX 3060 12 GB) cho E2/E3. Kaggle T4 khoảng 30 h/tuần cho các lượt nhiều seed. RTX 3050 local cho thử nhỏ.
- **CPU:** E4/E5/A1 chạy CPU được, giới hạn ≤ 6 core và MemoryMax.
- **Gọi LLM:** E1 cần sinh phản hồi từ 7 LLM mở, chạy local hoặc trên Kaggle.

**Ước tính lượng tính toán** (ước lượng thô, quy đổi từ các lượt đã chạy: một điều kiện, tức 1 ρ, khoảng 8 phương pháp, 5 seed, Qwen3-0.6B/1.7B, mất khoảng 95 phút trên Kaggle 2×T4, theo `REPORT.md`; thu phản hồi 8 LLM × 1.250 câu mất < 30 phút):

| Mục | GPU (giờ T4 hoặc 3060) | CPU | Ghi chú |
|---|---|---|---|
| E4 + E5 (baseline, chạy lại đủ seed) | 30–40 | 20–40 core-h | Lưới 4 điều kiện × 4 ρ, model 1,7B |
| E1 (2 tác vụ mới) | 15–20 | ít | Sinh phản hồi khoảng 1 h/tác vụ, phần còn lại là chạy learner |
| E2 (4B, 8B, lưới rút gọn) | 30–50 | ít | 4B đắt khoảng 2,5× và 8B khoảng 5× so với 1,7B; chạy trên wisdom1 |
| E3 (online 3–5 lượt) | 10–20 | ít | 1,7B trước, 4B nếu kịp |
| A1, T1, W1, W2 | 0–5 | ít | Chủ yếu phân tích và viết |
| **Tổng** | **khoảng 90–135** | **khoảng 30–50 core-h** | Dự phòng chạy lại: cộng 30% |

- **Nguồn GPU miễn phí:** wisdom1 chạy liên tục được khoảng 100+ h/tuần nếu không ai khác dùng. Kaggle khoảng 30 h/tuần, nhưng dùng chung với BEADS. Tổng cộng đủ cho kế hoạch trong 4–6 tuần tính toán.
- **Nếu thuê cloud:** khoảng 100–150 h GPU lớp A10/L4. Theo giá tham khảo, cỡ vài trăm USD; cần kiểm tra giá thực tế trước khi quyết.
- **Ổ đĩa:** khoảng 30 GB (cache model 4B khoảng 8 GB, 8B khoảng 16 GB, cộng checkpoint và phản hồi đã sinh).
- **API trả phí:** không cần, vì mọi nguồn phản hồi là LLM mở chạy trên máy.
- **Người:** 1 người làm khoảng 50% thời gian trong 12 tuần. Agent (Claude/Codex) chạy thí nghiệm và viết nháp; người duyệt và quyết.

**Rủi ro:**
1. Sang tác vụ mới mà tỷ giá vẫn về hoà vốn sớm như BFCL thật → vẫn là kết quả, nhưng cần trình bày như giới hạn, không như đóng góp chính.
2. T1 không ra được cận chặt → giữ phân tích thực nghiệm, bỏ lý thuyết, nhắm tạp chí hướng ứng dụng.
3. Máy wisdom1 dùng chung → có thể bị chiếm GPU; dự phòng bằng Kaggle.
4. Lịch 12 tuần trùng với các việc khác (BEADS hướng b, Agent Office).

**Cần anh Than quyết:**
- [x] Đồng ý hướng định vị lại (mục 3)? _(đã duyệt, theo người dùng 23/11)_
- [ ] Tạp chí đích ưu tiên, và có nộp workshop song song không?
- [ ] Thứ tự ưu tiên giữa NRF, BEADS (hướng b) và Agent Office trong 12 tuần tới.
- [ ] Danh sách tác giả.

## Nhật ký thực hiện
_Ghi theo dạng `- dd/mm [claude|codex] việc — kết quả — đường dẫn`._
- 23/11 [claude] Leader đã duyệt hướng mục 3. Bắt đầu E4/E5 (CPU, systemd-run ≤300% CPU, MemoryMax=3G, 1 job/lần). Code: `nrf/baselines.py` (MACE bán giám sát, RGPO-style = scalar/annotator từ Dawid–Skene EM, small-loss cross-fitted, co-teaching-style), `q1_e4_cpu.py`, `scripts/q1_stats.py`, `q1_a1_cpu.py`; test rò rỉ cho mọi method mới (29 test pass). Chạy lại TF-IDF seed 0 khớp chính xác số 18/11.
- 23/11 [claude] E4 XONG (CPU) — baseline small-loss/co-teaching-style ngang hoặc THẮNG Ctx-EB/CA-EB trên synthetic với learner embedding (vd. bge-base ctx40% ρ=.02: coteach 85.0, CA-EB 83.3, Ctx-EB 81.0, verified_only 79.2); Ctx-EB chỉ thắng rõ với TF-IDF + nhiễu ngữ cảnh ρ≥.1; BFCL thật: mọi method ≈ (±0.6), coteach tệ nhất, verified_only tốt nhất ở ρ=.25 — `results/q1_e4/`, `results/q1_e5/key_comparisons.md`
- 23/11 [claude] E5 XONG phần CPU — Holm toàn testbed (1248 so sánh): Ctx-EB > verified_only 30/48 ô, CA-EB 32/48; headline cũ xác nhận (+4.04 [2.67,5.47], Holm p=0.015). Phát hiện: learner BFCL (C=1000) không tái lập bit-by-bit (lệch ≤3 điểm/seed, TB +0.02) → mọi so sánh lấy từ 1 run tự chứa — `results/q1_e5/summary.md`
- 23/11 [claude] A1 XONG (CPU) — verify "đáng ngờ nhất" làm lệch độ tin cậy −45..−72 điểm và hạ accuracy tới −13.6 (28/48 so sánh có ý nghĩa sau Holm); phân tầng theo ngữ cảnh/ô ≈ random (|Δ|≤2.1, không có ý nghĩa) — `results/q1_a1/summary.md`
- 23/11 [claude] Nháp kết quả + đề xuất viết lại: `docs/Q1_RESULTS_DRAFT.md` (chưa sửa paper)
- 23/11 [codex] T_EXP_Q1 — chuẩn bị E3 vòng online tổng hợp và chọn MetaTool cho E1. E3, E1 và kiểm chứng GPU vẫn mở vì scope bắt buộc không tạo được, phiên này cũng thiếu thiết bị NVIDIA — `docs/tasks/T_EXP_Q1.report.md`.

- 23/11 [codex] E3 tổng hợp XONG — 20 seed, 4 vòng, 6 phương pháp, 2 kiểu nhiễu; đồng ngân sách .02 ở vòng cuối, co-teaching-style (context) 4,87× [3,31–6,77], small-loss (source) 5,29× [3,53–7,83] — `results/q1_e3/summary.md`.
- 23/11 [agy] T_PAPER_Q1 (W1) XONG — Bản thảo mới `paper_q1/` theo định vị §3 (elsarticle preprint, 32 trang, biên dịch tectonic thành công không lỗi citation/ref, `paper_q1.zip` 29 tệp tự chứa tải lên Overleaf); 6 bảng LaTeX và 4 hình vector PDF sinh tự động 100% từ dữ liệu thực trong results/; bao gồm lý thuyết T1 (Proposition 1 + chứng minh đầy đủ tại phụ lục A), phân tích E3 online, E4 baseline (báo cáo trung thực co-teaching/small-loss thắng Ctx-EB trên embedding), E5 thống kê (20 seed, Holm), A1 (lệch độ tin cậy do active label cleaning); các mục E1/E2 GPU còn thiếu được đánh dấu `\pending{...}` mà không bịa số — `paper_q1/main.pdf`, `docs/tasks/T_PAPER_Q1.report.md`.

- 23/11 [codex] E1 MetaTool — bốn tệp chú thích đã ghi, tải SmolLM2-1.7B vượt giới hạn RSS. Hàng đợi có lệnh thay thế dùng pread với scope 2,9 GB — `docs/tasks/GPU_QUEUE.md`.
- 23/11 [codex] T1 XONG — chứng minh MSE hữu hạn mẫu, 9 cấu hình Monte Carlo, 29 test đạt, LaTeX đã biên dịch thử cùng elsarticle — `docs/theory/`, `results/theory_t1/`, `docs/tasks/T_THEORY_Q1.report.md`.

- 24/11 [codex] E1 MetaTool hoàn tất. Tương tác nguồn × ngữ cảnh có p danh nghĩa 0,0199. Tỷ giá điểm giảm về gần 1 khi tăng ngân sách, CI rộng. Không có chênh lệch có ý nghĩa sau Holm trong 80 so sánh → `results/q1_e1/`.

- 2026-11-24 [claude] E5 GPU ρ∈{.02,.05} (Qwen3-0.6B QLoRA, 5 seed) XONG → `results/q1_gpu/summary.md`. Không phương pháp nào vượt verified-only; tỷ giá không xác định (n.i.). "Learner mạnh → tỷ giá thấp" đúng cho Ctx-EB/source prior, không đúng cho CA-EB. Paper cập nhật (`paper_q1/tables/gpu_lowrho.tex`, abstract, intro, conclusion, limitations); audit mục 12 trong `docs/tasks/PAPER_AUDIT.md`. E2 (Qwen3-4B/8B) vẫn mở.

- 03/12 [codex] W1 cập nhật V4 từ kết quả lưu trữ: VMS đủ ứng viên, GLC, 6 ô VMS-SFT và DPO v3 → paper_q1_v3/, docs/tasks/T_NRF_PAPER_V4.report.md.
- 03/12 [codex] W1 cập nhật V4B từ archive VMS-SFT đủ 8 ô, kiểm tra bảng và biên dịch hai PDF → `paper_q1_v3/`, `docs/tasks/T_NRF_PAPER_V4.report.md` (mục V4B).
- 04/12 [codex] W1 cập nhật V6 quanh VMS-Stack-Cal, nhập kết quả đăng ký trước và pooled SFT 0.6B, kiểm tra hai PDF → `paper_q1_v3/`, `docs/tasks/T_NRF_PAPER_V6.report.md`.

- 04/12 [codex] W1 cập nhật V7 theo phản biện V6, giới hạn phạm vi ở linear scorers, kiểm tra hai PDF → `paper_q1_v3/`, `docs/tasks/T_NRF_PAPER_V7.report.md`.
