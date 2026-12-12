# Handover to Claude — OpenClaw-RL → Noise-Robust Feedback Learning

**Ngày bàn giao:** 13/11/2026  
**Ngôn ngữ làm việc:** Tiếng Việt (paper, tin nhắn gửi leader và nội dung học thuật có thể dùng tiếng Anh)  
**Trạng thái:** Đã có đề cương và một thử nghiệm CPU tổng hợp; **chưa chạy Qwen3/QLoRA trên GPU/Kaggle**.  
**Ưu tiên hiện tại:** Hỗ trợ chạy thí nghiệm thật trên Kaggle Free hoặc RTX 3050 8GB, kiểm tra tính hợp lệ và cải tiến phương pháp để vượt baseline mạnh.

> **Dành cho Claude:** Tài liệu này tóm tắt toàn bộ cuộc trao đổi trước đó và phân biệt rõ kết quả thực nghiệm đã có với các đề xuất chưa kiểm chứng. Nếu người dùng đính kèm thêm `Noise_Robust_Feedback_Research_Kit.zip`, hãy đọc mã và README trước khi thay đổi hoặc chạy. Nếu không có ZIP, vẫn có thể dùng thông tin bên dưới làm đặc tả để tái triển khai.

## 1. Bối cảnh cuộc trò chuyện

1. Người dùng gửi bài báo [OpenClaw-RL: Train Any Agent Simply by Talking — arXiv:2603.10165](https://arxiv.org/abs/2603.10165), yêu cầu phân tích chuyên sâu: mục tiêu, kiến trúc, thuật toán, benchmark, novelty, hạn chế.
2. Đã phân tích hai kỹ thuật quan trọng:
   - **GRPO:** sinh nhiều câu trả lời/trajectory, tính group-relative reward advantage, tối ưu clipped policy objective.
   - **On-Policy Distillation (OPD):** dùng teacher có hint để hướng phân phối token của student trên trajectory gần/on-policy; OpenClaw-RL kết hợp GRPO và OPD qua hybrid loss.
3. Người dùng từng yêu cầu PowerPoint tiếng Việt. Đã tạo `OpenClaw_RL_Phan_tich_bai_bao.pptx` (17 slides).
4. Do giới hạn phần cứng **RTX 3050 8GB hoặc Kaggle Free**, người dùng hỏi hướng paper khả thi hơn; đã thảo luận 5 hướng (Budget-Aware Feedback Routing, Noise-Robust Feedback Learning, Adaptive Hint Selection, Memory-to-LoRA Consolidation, Lightweight GRPO).
5. Ban đầu đã thiết kế đề cương hướng 1 (Budget-Aware Feedback Routing), nhưng người dùng **đính chính muốn hướng 2**, đồng thời yêu cầu **chạy test thử và soạn tin nhắn tiếng Anh gửi leader** để xin nhận xét sau khi đọc OpenClaw-RL.
6. Đã chọn hướng 2, thiết kế pilot CPU, chạy bằng môi trường hiện có, chuẩn bị mã Qwen3/QLoRA cho Kaggle và tin nhắn tiếng Anh.
7. Người dùng hỏi liệu ChatGPT có điều khiển trình duyệt Kaggle khi họ đăng nhập không; được hướng dẫn sử dụng chế độ **Work** nếu có để điều khiển website. **Chưa có xác nhận rằng notebook Kaggle đã được mở, đăng nhập, hoặc chạy.**
8. Yêu cầu mới nhất: tổng hợp mọi thứ thành file Markdown để giao Claude tiếp tục công việc.

## 2. Hướng paper đã được lựa chọn (KHÔNG phải hướng 1)

**Working title:** **Trust Before Learning: Reliability-Aware Feedback Adaptation for Resource-Constrained Language Agents**  
**Viết tắt phương pháp hiện tại:** **VCFL — Verifier-Calibrated Feedback Learning**  
**Hướng phát triển đề xuất:** Context-Aware VCFL (độ tin cậy có điều kiện theo task/domain/tool và bằng chứng).

### Research question

> How can a small tool-using language agent selectively learn from next-state corrections when feedback may be incorrect, ambiguous, or contradictory, verifier access is sparse, and computation is limited?

### Động lực từ OpenClaw-RL

OpenClaw-RL học từ next-state feedback gồm evaluative signal (reward) và directive signal (hint). Nghiên cứu được đề xuất tập trung vào vấn đề **upstream trước khi cập nhật policy**: liệu feedback/hint/reward có đáng tin để dùng huấn luyện không, đặc biệt nếu tool result, người phản hồi hay annotator có thể sai hoặc mâu thuẫn?

**Không cần tái hiện hạ tầng RL GRPO+OPD của OpenClaw-RL.** Phạm vi khả thi trước mắt là supervised corrective-feedback learning bằng mô hình nhỏ, kiểm chứng tự động và reliability weighting.

### Điểm cần chứng minh để đủ novelty

- Chỉ thêm confidence score, filter noisy feedback hoặc source-reliability global **không đủ mới**.
- Phải xử lý **context-dependent reliability**: một người/nguồn có thể đúng ở API/domain A nhưng sai ở B.
- Kết hợp **sparse verifier evidence** (unit test/tool execution/JSON schema) với history/context; không được dùng hidden ground truth cho feedback chưa verified.
- Có thể nghiên cứu **learning utility**: không vứt bỏ các corrective feedback khó nhưng hữu ích chỉ vì seed model có confidence thấp.
- So sánh nghiêm ngặt với source-prior, verifier-corrected, verified-only và confidence filtering; nếu làm LLM paper phải thêm baseline từ robust learning phù hợp.

Related work cần đọc và kiểm chứng sâu hơn:
- OpenClaw-RL: https://arxiv.org/abs/2603.10165
- ROPO (ICML 2025): https://proceedings.mlr.press/v267/liang25d.html
- RGPO / Reliability-Aware LLM Alignment (ICML 2026): https://proceedings.mlr.press/v306/huang26co.html
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B

**Quan trọng:** Chưa có bằng chứng hướng này đủ tính mới hoặc chắc chắn publish được. Claude nên rà soát related work mới, không tự khẳng định `first` hoặc SOTA.

## 3. Định nghĩa bài toán và công thức

Một interaction ở bước $t$ gồm:

- $x_t$: task và trạng thái agent;
- $a_t$: tool/action mà agent đã thực hiện;
- $f_t$: feedback/correction, có thể chứa label hành động được đề xuất $\tilde y_t$;
- $z_t$: nguồn feedback/annotator;
- $v_t$: kết quả verifier nếu có;
- $h_t$: history hoặc bối cảnh.

Nhãn đúng $y_t^*$ chỉ được nhìn thấy khi verifier thật sự cung cấp, hoặc trong simulator để tính metric sau thí nghiệm. **Không sử dụng nhãn này để học từ các trường hợp unverified**.

Ước lượng độ tin cậy:

$$q_t=P(\tilde y_t=y_t^*\mid x_t,a_t,f_t,z_t,v_t,h_t).$$

Đối với phản hồi chưa verified, một baseline VCFL dùng $w_t=q_t^2 \mathbb 1[q_t\geq\tau]$ (với threshold ban đầu khoảng 0.5). Phản hồi verified được thay bằng label đúng nếu tool/verifier đưa ra nhãn duy nhất, với weight 1. Loss supervised weighted:

$$\mathcal{L}(\theta)=-\frac{\sum_t w_t\log p_\theta(y_t\mid x_t)}{\sum_t w_t+\epsilon}.$$

**Hướng cải tiến**: độ tin cậy phân cấp hoặc có điều kiện theo source × domain × action, kết hợp prior (Bayesian shrinkage) để không overfit ở nhóm có ít verifier. Một thành phần utility/difficulty có thể được thử nhưng cần ablation:

$$w_t=q_t^\gamma\,\operatorname{clip}(1-p_{seed}(\tilde y_t\mid x_t),d_{min},d_{max}).$$

Đừng mặc định công thức utility cải thiện kết quả: trọng số cao cho mẫu khó cũng có thể khuếch đại nhãn sai.

## 4. Thí nghiệm CPU ĐÃ CHẠY (không phải GPU/LLM)

**Môi trường:** Python 3.13, CPU; numpy/pandas/scikit-learn; TF-IDF + Logistic Regression. Không có CUDA hoặc checkpoint Hugging Face trong môi trường lúc chạy.

**Synthetic tool-routing task:** 4 tool classes (`search_record`, `create_record`, `update_record`, `delete_record`). Mỗi seed có 80 clean seed samples, 640 noisy adaptation feedback samples, 360 unseen test requests. 8 random seeds. Noise levels 0%, 20%, 40% (nominal). Verifier coverage mặc định ~25%. Nguồn annotator có noise khác nhau. Đã chạy stress test với verifier 10%, 25%, 50% tại noise 40%.

| Phương pháp | 0% noise | 20% noise | 40% noise |
|---|---:|---:|---:|
| Naive — learn all feedback | 88.3% | 81.2% | 68.8% |
| Verifier-corrected | 88.3% | 82.3% | 75.5% |
| **VCFL** | **88.3%** | **82.7%** | **77.6%** |
| **Source-reliability prior** | 88.2% | **82.8%** | **78.4%** |

**Cực kỳ quan trọng khi báo cáo:** Ở noise 40%, VCFL **+8.8 percentage points** so với Naive, nhưng **−0.8 percentage points** so với source-prior baseline. Do đó **chưa chứng minh phương pháp mới vượt baseline mạnh**. Không được chỉ nhấn mạnh mức +8.8 mà bỏ qua kết quả thua source-prior.

Stress test noise 40% theo verifier coverage:

| Verifier rate | Naive | VCFL | Source-prior |
|---|---:|---:|---:|
| 10% | 68.8% | 73.5% | **74.5%** |
| 25% | 68.8% | 77.6% | **78.4%** |
| 50% | 68.8% | **83.7%** | 83.4% |

Bản pilot có 4 unit tests đã pass. CSV gốc lưu từng seed. Các kết quả trên **không thể dùng làm kết quả Qwen3 hay agent benchmark thực tế**. Nhược điểm hiện tại: bài toán quá đơn giản, nhiễu chủ yếu theo source, không có hành động dài hạn, không đo real agent success, chưa có strict external validation. Mức 40% là target noise, realized noise trong log khoảng 38.9%.

## 5. Gói mã đã chuẩn bị

**Gói ZIP:** `Noise_Robust_Feedback_Research_Kit.zip` (người dùng cần tải và đính kèm thêm cho Claude nếu Claude không có quyền truy cập file trong phiên ChatGPT này).

Các file quan trọng trong ZIP:

```text
noise_robust_feedback/
  README.md                       # Cách chạy, phương pháp, cảnh báo
  PROPOSAL.md                     # Research proposal chi tiết
  pilot_cpu.py                    # Thí nghiệm synthetic CPU đã chạy
  kaggle_qlora.py                 # Qwen3 0.6B QLoRA; mới syntax-checked
  Kaggle_Qwen3_QLoRA.ipynb       # Notebook Kaggle; CHƯA chạy GPU
  tests.py                        # 4 unit tests
  leader_message.txt              # Tin nhắn tiếng Anh đã soạn
  cpu_pilot_plot.png
  results/raw_results.csv         # Dữ liệu per seed
  results/summary.csv
  verify_0.10/, verify_0.25/, verify_0.50/
```

Các lệnh chạy lại pilot CPU (từ thư mục có mã):

```bash
python pilot_cpu.py --seeds 8 --noise 0.0 0.2 0.4 --verify-rate 0.25 --out results
python pilot_cpu.py --seeds 8 --noise 0.4 --verify-rate 0.10 --out verify_0.10
python pilot_cpu.py --seeds 8 --noise 0.4 --verify-rate 0.50 --out verify_0.50
python -m pytest -q tests.py
```

## 6. Mục tiêu chạy test tiếp theo trên RTX 3050 8GB / Kaggle Free

### Phần cứng và lựa chọn mô hình

- Primary model: `Qwen/Qwen3-0.6B`.
- Training: 4-bit NF4 QLoRA, LoRA rank 8, target q/v projections, single GPU, batch size 1, hạn chế max sequence length và gradient accumulation nếu thiếu VRAM.
- GPU: RTX 3050 8GB hoặc Kaggle GPU T4 (nếu còn quota và có quyền sử dụng). Không được giả sử T4x2 có VRAM cộng dồn 32 GB cho một tiến trình.
- Kaggle P100 đã được công bố ngừng vào 15/09/2026; phải kiểm tra accelerator hiện đang được cấp, quyền Internet và quota tại thời điểm chạy.
- GPU experiment đã chuẩn bị code **nhưng chưa được chạy end-to-end**, nên khả năng tương thích transformers/PEFT/QLoRA và VRAM vẫn phải được kiểm chứng.

### Ưu tiên triển khai an toàn và nhanh

1. Đọc `README.md`, `kaggle_qlora.py` và notebook, audit lỗi trước khi chạy.
2. Trên Kaggle: đăng nhập bằng tài khoản của người dùng **qua UI an toàn, không yêu cầu gửi mật khẩu hoặc token vào chat**; bật GPU nếu hệ thống cho phép.
3. Cài dependency và tải model (cần bật Internet hoặc đính kèm model trong Kaggle Dataset nếu không thể bật mạng).
4. Chạy CUDA detection, sau đó smoke test `--max-steps 5 --n-test 8`.
5. Nếu chạy được, so sánh tuần tự 3 baselines ở noise 40% trước: `naive`, `verified_all`, `vcfl`. **Bổ sung source-prior GPU baseline**; đây là baseline cực kỳ quan trọng vì nó thắng VCFL trong CPU pilot. Code GPU bản đầu có thể chưa hỗ trợ phương pháp này, cần kiểm tra/sửa.
6. Ghi lại CUDA device, versions, thời gian, peak VRAM, train loss, generated tool-call accuracy và đường dẫn output. Mỗi method phải bắt đầu lại từ cùng base checkpoint.
7. Sau smoke test, mới mở rộng 3 seeds × noise {0, 0.2, 0.4}, matched verifier coverage, dữ liệu split by API family và ablation context-aware reliability.
8. Không tự nhận đã chạy hoặc có điểm GPU trước khi thực thi thật; nếu không thể dùng Kaggle/cloud browser, hãy cung cấp notebook/script có thể chạy thủ công cùng chỉ dẫn cụ thể.

Lệnh demo **chỉ sử dụng khi đã có file trong `/kaggle/working/`**:

```bash
pip install 'transformers>=4.54,<5' 'peft>=0.15' 'accelerate>=1.5' bitsandbytes scikit-learn scipy pandas
python kaggle_qlora.py --method vcfl --noise 0.4 --n-test 8 --max-steps 5 --out /kaggle/working/smoke_vcfl
python kaggle_qlora.py --method naive --noise 0.4 --max-steps 80 --out /kaggle/working/naive
python kaggle_qlora.py --method verified_all --noise 0.4 --max-steps 80 --out /kaggle/working/verified
python kaggle_qlora.py --method vcfl --noise 0.4 --max-steps 80 --out /kaggle/working/vcfl
```

Nếu lỗi OOM, trước hết giảm max_length, số token đánh giá, batch, LoRA rank, hoặc số target modules. Không tự ý dùng ngân sách GPU lớn ngay từ đầu.

### Protocol cho paper đủ thuyết phục

- Mở rộng từ tool-classification sang **mock APIs có JSON Schema, arguments, tool execution results**; có thể dùng BFCL subset riêng để kiểm tra external generalization nếu phù hợp.
- Data split: calibration, online adaptation, validation, **locked held-out test**, group split theo API family/template để giảm leakage.
- Noise: random flip, annotator/source bias, domain-specific error, contradictory corrections, ambiguous instructions; verifier access: 0%, 10%, 25%, 50%.
- Baselines: frozen model, naive SFT, verified-only, verifier-corrected, confidence filter, source-prior, Context-Aware VCFL; tùy điều kiện thêm robust-learning baseline từ ROPO/RGPO được chuyển đổi công bằng sang label correction.
- Metrics: tool/action accuracy, macro-F1, noisy-feedback accepted rate, calibration (ECE/Brier nếu phù hợp), success on unseen API families, mean±SD trên >=3 seeds, paired CI, GPU-seconds, peak VRAM, số token, clean-task regression.
- Đánh giá chất lượng **đồng thời với chi phí**, nhưng không tuyên bố cost efficiency nếu chưa đo GPU-seconds thực tế.

## 7. Thông điệp tiếng Anh đã soạn gửi leader

> Hi,  
>  
> After reading OpenClaw-RL (arXiv:2603.10165), I am considering a more focused and computationally feasible follow-up direction: **“Trust Before Learning: Reliability-Aware Feedback Adaptation for Resource-Constrained Language Agents.”**  
>  
> OpenClaw-RL learns from next-state signals, including evaluative rewards and directive hints. My question is what happens when those signals are noisy, contradictory, or incorrectly attributed to an agent's action. I would like to investigate a lightweight method that combines sparse tool-based verification, feedback consistency, and calibrated reliability estimates to decide which corrections should influence training. The aim is to run the main experiments with Qwen3-0.6B and QLoRA on an RTX 3050 8GB or Kaggle's free T4 GPUs, without reproducing OpenClaw-RL's full infrastructure.  
>  
> I have completed a small CPU-only synthetic pilot (not an LLM experiment). At 40% target feedback noise, naive learning reached 68.8% tool-routing accuracy, while a reliability-weighted approach reached 77.6% across eight seeds. However, a simpler source-reliability baseline reached 78.4%, so the proposed method does not yet beat the strongest baseline. This suggests the next step should focus on context-dependent reliability and stronger tool-grounded evidence rather than confidence filtering alone.  
>  
> I am also reviewing related work such as ROPO (ICML 2025) and RGPO (ICML 2026) to avoid claiming novelty for an already studied idea.  
>  
> **Do you think this is a promising direction for a small-scale research paper?** In particular, would you recommend focusing on context-dependent feedback reliability, or is there a more important open problem around the trustworthiness of next-state feedback in OpenClaw-RL?

## 8. Những việc cần Claude ưu tiên làm tiếp

**Task A — Audit:** Mở các file của ZIP, xác minh file thực sự tồn tại/chạy được, rà soát lỗi code, data leakage, khả năng so sánh công bằng, cấu hình QLoRA và điều kiện đánh giá. Không dựa trên lời tóm tắt thay cho mã thực tế nếu ZIP đã được cung cấp.

**Task B — GPU smoke test:** Nếu Claude có browser/computer-use truy cập Kaggle sau khi người dùng tự đăng nhập, chạy notebook 5 steps, ghi lại console output và thực tế GPU. Nếu không có khả năng điều khiển trình duyệt, đưa hướng dẫn rõ ràng để người dùng chạy và gửi lại log; không giả vờ đã chạy.

**Task C — Strong baseline:** Thêm source-reliability weighting vào training GPU. Không coi VCFL là thành công nếu chỉ thắng naive.

**Task D — Research improvement:** Thiết kế một Context-Aware VCFL đủ khác biệt, tối ưu gọn nhẹ và thử nghiệm domain-specific noise; đo lợi ích trên held-out API families so với source-prior.

**Task E — Paper readiness:** Tạo bảng kết quả tái lập, viết proposal/paper structure, nói rõ hạn chế, chỉ đưa conclusion khi có bằng chứng.

### Prompt ngắn để người dùng gửi kèm file cho Claude

> Please read this handover document and the attached `Noise_Robust_Feedback_Research_Kit.zip` carefully. Continue **direction 2: Noise-Robust Feedback Learning**, not the earlier Budget-Aware Routing direction. First audit the existing pilot and Kaggle QLoRA code, then help me execute an actual Qwen3-0.6B GPU smoke test on Kaggle after I log in safely. Add a fair source-reliability baseline and propose a context-aware reliability mechanism that can outperform it on domain-specific noisy agent feedback. Keep actual executed results strictly separate from planned experiments, measure GPU time/VRAM, avoid data leakage, and produce reproducible code plus a concise research report. My constraints are an RTX 3050 8GB or Kaggle Free.

---

**Tóm tắt một câu:** Nghiên cứu hiện tại là **Noise-Robust Feedback Learning (VCFL)**, đã có CPU synthetic pilot nhưng VCFL **chưa thắng source-reliability baseline**, và bước quan trọng nhất là **chạy Qwen3-0.6B QLoRA thật trên Kaggle cùng với cải tiến độ tin cậy theo ngữ cảnh**.
