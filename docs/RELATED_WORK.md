# Giai đoạn 0 — Rà soát related work & định vị novelty (13/11/2026)

> Phương pháp: tìm kiếm web + đọc abstract/HTML các bài gần nhất. Những mục ghi "(chỉ abstract)" CHƯA đọc toàn văn —
> cần đọc lại trước khi trích dẫn chi tiết trong paper.

## 1. Bản đồ các nhóm công trình

| Nhóm | Công trình tiêu biểu | Độ tin cậy được mô hình hoá thế nào | Có verifier/gold thưa? | Khác biệt với chúng ta |
|---|---|---|---|---|
| **Động lực** | OpenClaw-RL (Wang et al., arXiv 2603.10165, 2026) | Không mô hình hoá; PRM majority-vote gán ±1/0 cho next-state signal | Không | Bài báo tự nêu rủi ro *misleading or malicious feedback* ở phần kết luận nhưng không xử lý → khoảng trống trực tiếp |
| Preference noise | ROPO (Liang et al., ICML 2025, arXiv 2404.04102) | Không theo nguồn; robust loss + lọc mẫu theo độ bất định của chính mô hình | Không | Thuộc họ "self-confidence filtering" — chính là họ phương pháp mà pilot của ta cho thấy **vứt bỏ correction khó-nhưng-đúng** |
| Preference noise, theo annotator | **RGPO** (Huang et al., ICML 2026, arXiv 2607.20515) | **Một scalar/annotator** = trung bình đường chéo confusion matrix (EM, kiểu Dawid–Skene). Không phụ thuộc prompt/chủ đề | **Không** (nhãn ẩn suy bằng EM) | Đối thủ gần nhất. Ta khác ở: (i) độ tin cậy **có điều kiện theo ngữ cảnh**, (ii) dùng **bằng chứng verifier thưa** (tool execution), (iii) correction cho **agent tool-call**, không phải preference pair. RGPO không so với Dawid–Skene/ROPO → ta nên so cả hai |
| Crowdsourcing kinh điển | Dawid & Skene (1979); MACE (Hovy et al., 2013) | Confusion matrix / spam-rate theo annotator, toàn cục | Không | Baseline bắt buộc |
| Crowdsourcing theo instance | **Li et al. 2019** (arXiv 1905.04981) "Modelling Instance-Level Annotator Reliability" | Mạng FF: P(annotator đúng \| instance, annotator) – **phụ thuộc instance** | Không (EM/CE, không gold) | **Đã có ý tưởng "độ tin cậy phụ thuộc ngữ cảnh"** → không được claim là mới. Gain so với DS nhỏ (93.0 vs 92.6 RTE). Ta phải: dùng nó làm baseline, và chỉ claim phần **verifier thưa + agent + ngân sách verify** |
| Crowdsourcing theo chủ đề | CSLDA (Nguyen et al., CoNLL 2015) | Topic model + crowd model | Không | Liên quan, cite |
| LLM judges aggregation | AGORA (arXiv 2611.05556, chỉ abstract); "Calibrate, Don't Curate" (arXiv 2605.09702, chỉ abstract); Beyond Majority Voting (arXiv 2510.01499) | Trọng số/judge toàn cục (IRT); calibration trên tập gán nhãn nhỏ | Có tập calibration nhỏ ("Calibrate") | Bối cảnh *đánh giá*, không phải *học policy*. "Calibrate, Don't Curate": giữ judge yếu nếu bias học được → trùng ý ta "không vứt feedback có hệ thống sai" (có thể **sửa nhãn** thay vì bỏ) |
| Ngân sách verify | Active Label Cleaning (Bernhardt et al., Nat. Commun. 2022, arXiv 2109.00574); Clean or Annotate (Chen et al., 2021, arXiv 2110.08355); AURA (arXiv 2606.19714, chỉ abstract) | Ưu tiên mẫu có xác suất sai cao & dễ gán | Có (người sửa) | Ý tưởng "verify mẫu nào" **đã có** cho dataset tĩnh & LLM judge. Ta chỉ có thể claim: phân bổ verify theo **độ bất định của ô (nguồn × ngữ cảnh)** để học policy agent — phải so với Active Label Cleaning làm baseline |
| Agent học từ feedback nhiễu | Hypothesis-Driven Skill Optimization (arXiv 2606.22330, chỉ abstract: lật 20% nhãn success/failure); Reinforced Agent (arXiv 2604.27233) | Gating/không cho feedback chưa verify sửa trực tiếp | Một phần | Gần về bối cảnh nhưng không mô hình hoá độ tin cậy theo nguồn |
| SLM tool-calling | Small LMs for Agentic Tool Calling (arXiv 2512.15943); TinyLLM (arXiv 2511.22138) | – | Execution-based eval (BFCL) | Nguồn benchmark/thiết lập cho thí nghiệm thật |

## 2. Kết luận định vị (trung thực)

1. **KHÔNG được claim**: "first to model context-dependent annotator reliability" (Li 2019 đã làm), "first reliability-aware
   learning from noisy feedback" (RGPO, ROPO), "first budgeted verification" (Active Label Cleaning, AURA).
2. **Khoảng trống có thể claim (cần xác nhận lại khi viết):** trong học **online từ next-state feedback của agent**
   (bối cảnh OpenClaw-RL), chưa thấy công trình nào **đồng thời** (a) có nhiều nguồn feedback dị chất, (b) có verifier
   thực thi tool **thưa**, (c) ước lượng độ tin cậy **có điều kiện theo ngữ cảnh** từ chính bằng chứng verifier đó, và
   (d) cân nhắc **verify ở đâu** dưới ngân sách. Đây là đóng góp kiểu *problem formulation + empirical study*,
   không phải thuật toán đột phá.
3. **Phát hiện có giá trị từ pilot**: lọc theo confidence của mô hình (họ ROPO / small-loss) loại bỏ đúng những
   correction dạy *quy ước mới* — hiện tượng đã biết trong noisy-label learning nhưng chưa thấy kiểm chứng cho
   correction của agent. Đây nên là một "finding" chính của paper.

## 3. Baseline bắt buộc phải thêm (so với code hiện tại)

| Baseline | Trạng thái |
|---|---|
| naive / verified_only / verifier_corrected / conf_filter / source_prior / vcfl | ✅ đã có |
| **Dawid–Skene** (EM, confusion matrix theo nguồn, semi-supervised với mẫu verified) | ❌ cần thêm |
| **Instance-level reliability (Li et al. 2019)** rút gọn: logistic P(đúng \| nguồn, đặc trưng ngữ cảnh) | ❌ cần thêm (ctx_prior là bản rời rạc) |
| **ROPO-style** (robust loss + lọc theo độ bất định của mô hình) chuyển sang label-correction | ❌ cần thêm (conf_filter là xấp xỉ thô) |
| **RGPO-style** (độ tin cậy scalar/annotator qua EM, scale loss) | ≈ Dawid–Skene + source weighting |
| Verify ngẫu nhiên vs **Active Label Cleaning** vs phân bổ theo bất định của ô | ❌ cần thêm (nếu theo hướng ngân sách) |

## 4. Nguồn

- OpenClaw-RL: https://arxiv.org/abs/2603.10165 · https://github.com/Gen-Verse/OpenClaw-RL
- ROPO: https://arxiv.org/abs/2404.04102 · https://icml.cc/virtual/2025/poster/46424
- RGPO: https://arxiv.org/abs/2607.20515 · https://github.com/GenieHuang/RGPO · https://icml.cc/virtual/2026/poster/66787
- Li et al. 2019 instance-level reliability: https://arxiv.org/abs/1905.04981
- CSLDA (CoNLL 2015): https://home.cs.colorado.edu/~jbg/docs/2015_conll_cslda.pdf
- AGORA: https://arxiv.org/abs/2611.05556
- Calibrate, Don't Curate: https://arxiv.org/abs/2605.09702
- Beyond Majority Voting: https://arxiv.org/abs/2510.01499
- Active Label Cleaning: https://arxiv.org/abs/2109.00574
- Clean or Annotate: https://arxiv.org/abs/2110.08355
- AURA: https://arxiv.org/abs/2606.19714
- Hypothesis-Driven Skill Optimization: https://arxiv.org/abs/2606.22330
- Reinforced Agent: https://arxiv.org/abs/2604.27233
- SLM tool calling: https://arxiv.org/abs/2512.15943 · TinyLLM: https://arxiv.org/abs/2511.22138
- Dawid & Skene (1979), JRSS-C 28(1):20–28 (kinh điển, chưa mở lại)
