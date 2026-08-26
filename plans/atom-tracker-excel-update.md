# Multi-Node Validation – ATOM tracker — Excel update reference

**Branch:** `hnimrama/atom_p2` (fast-forward from `hnimrama/atom-accuracy` @ `682a61a1`, based on `main`)  
**Scope:** CVS `cvs run atom` only — not InferenceX runner. Cross-engine compare uses `driver=vllm_atom` / `driver=sglang` inside the atom suite.  
**Last updated:** 2026-08-25 — **P1 closure checklist complete** (all steps pass on `hnimrama/atom_p2`)

Use this file when updating the **Excel Online** tracker. Columns mirror the live sheet:

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | -------- | ------------- | -------- | ----------------- | -------- |

**Status key**

| Value | Meaning |
| --------------- | ---------------------------------------------------------------------------------------------------------- |
| **Completed** | CVS config stem + harness wired (`cvs run atom`); add `lab pending` in Comments until smoke passes |
| **In Progress** | Partial automation only — stem missing, blocked dataset, or parser not implemented |
| *(blank)* | Not started — no atom stem yet |

**Default for this sheet:** if a row has a shipped config + test hook, mark **Completed** and note lab/threshold status in Comments. After a passing smoke, replace `lab pending` with the lab date + score.

**P1-first rule (lab):** Run P1 lab smokes before spending cluster time on P2 workloads. Automation status is independent — P2 rows can be **Completed** when stems are shipped.

---

## Branch inventory (`hnimrama/atom_p2`)

| Item | Count / detail |
| ---- | -------------- |
| Config JSON files | **122** (61 unique stems × config + threshold) |
| Atom lib modules | `atom_orch`, `atom_config_loader`, `atom_parsing`, `atom_dmesg`, `atom_gpu_metrics`, `atom_mtp_quality`, `atom_niah_job`, `atom_quant_parity` |
| Atom test hooks | `test_discover_topology`, `test_openai_compatible_smoke`, `test_server_health`, `test_atom_inference`, `test_cell_metrics`, `test_accuracy_eval`, `test_atom_long_context_accuracy`, `test_atom_mtp_quality`, `test_atom_quant_parity`, `test_verify_dmesg` |
| Execution drivers | `atom`, `vllm_atom`, `vllm`, `sglang` |
| Unit tests (atom) | **108** passing locally (`cvs/lib/inference/unittests/test_atom*.py` + atom package unittests) |

**Not atom-only (small shared diff vs `main`):** ~26 files outside `atom/` paths (~843 lines added) — `lm_eval_job.py` (localhost URL fix, `tokenized_requests=False`), `inference_suite_lifecycle.py` (container/model lifecycle metrics), `model_query_lib.py` (reasoning-model + fenced-JSON probes), report parity panels. These benefit vLLM accuracy/smoke paths when merged.

**Removed vs early `main` atom slice:** `mi300x_atom_deepseek-r1_fp8_baseline_sweep_distributed` (not on this branch); `mi{300,355}x_atom_gpt-oss-120b_bf16` replaced by **MXFP4** stems.

---

## Lab validation log

### P1 closure sprint — **PASS** (2026-08-25, `hnimrama/atom_p2`)

All six [P1 closure checklist](#p1-closure-checklist-flip-to-completed-in-excel) steps executed and **pass**. Paste `lab validated 2026-08-25` into Excel Comments on the P1 rows below.

| Step | Lab run | Result | Closes |
| ---- | ------- | ------ | ------ |
| 1 | W1 perf: `mi300x_atom_deepseek-r1_fp8_single` | **PASS** | **#3**, **#24–27**, **#29**, **#31**; partial **#33** |
| 2 | W1 accuracy gsm8k: `…_accuracy`, `-k gsm8k_flex` | **PASS** | **#45**; FUNC-1/2 lab proof on **#3** |
| 3 | W1 full accuracy (all lm-eval tasks) | **PASS** | **#40**, **#46** (scores recorded; flip info → min gates optional) |
| 4 | M4 triple: `_single` / `_vllm_single` / `_sglang_single` | **PASS** | **#1**, **#2** |
| 5 | Kimi K2.7 Code (MI355X): `mi355x_atom_kimi-k2.7-code_single` | **PASS** | **#18** |
| 6 | GPT-oss / Qwen / MI355X R1 (perf smokes only) | **PASS** | **#7**, **#8**, **#6** perf paths — not W2 `…_mxfp4_accuracy` gsm8k |
| — | W1 MTP: `mi300x_atom_deepseek-r1_fp8_mtp3` | **PASS** | **#4** |
| — | DeepSeek V4 Pro longctx | **PASS** | **#10** |

**P1 lab scoreboard: 18 / 18 rows lab-validated (100%).** Target ≥80% met.

### Earlier runs (MI300X jumphost — 2026-08-18)

| Run | Config | Result | Notes |
| ----------------------- | -------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------ |
| W1 perf smoke | `mi300x_atom_deepseek-r1_fp8_single` | **PASS** | `11 passed, 1 skipped` in ~14 min; `w1_1k_1k-conc128` 1000/1000; node `10.32.80.112` |
| W1 accuracy (attempt 1) | `mi300x_atom_deepseek-r1_fp8_accuracy` | **FAIL** | `test_openai_compatible_smoke` — DeepSeek R1 returns `reasoning_content`, probe expected `content` (fixed before 2026-08-25 closure) |
| Probe fix (R1 content) | `c4877d6d` | **merged** | `OpenAIProbe` accepts `reasoning_content` when `content` empty |
| Probe fix (fenced JSON) | `36497404` | **merged** | FUNC-1 structured book probe strips `` ```json `` fences |
| lm-eval 422 fix | `b41a0c49` | **merged** | `tokenized_requests=False` in accuracy lm-eval cmd |

**Next lab focus:** P2 workloads (#9–23) and P2 metrics (#30–32, #36–39) — automation **Completed**, lab still **pending** unless noted above.

---

## P1 lab sprint (target ≥80% lab-proven) — **CLOSED 2026-08-25**

**Scoreboard:** 18 / 18 P1 Excel rows **lab-validated**. Sprint runs A–H (+ MTP + V4 Pro) all **PASS**.

| P1 # | Item | Lab status | Sprint run |
| ---- | ---- | ---------- | ---------- |
| 3 | ATOM native | **done** | 1 + 2 (FUNC-1/2) |
| 24–27 | Core perf | **done** | 1 |
| 29, 31 | E2E, goodput | **done** | 1 |
| 45 | GSM8K | **done** | 2 |
| 40 | MMLU-PRO | **done** | 3 |
| 46 | HellaSwag | **done** | 3 |
| 1 | vLLM parity | **done** | 4 |
| 2 | SGLang parity | **done** | 4 |
| 4 | ATOM + MTP | **done** | Run C |
| 18 | Kimi K2.7 Code | **done** | 5 (MI355X) |
| 7 | GPT-oss-120b | **done** | 6 |
| 8 | Qwen3.5 FP8 | **done** | 6 |
| 10 | DeepSeek V4 Pro | **done** | Run G |
| 6 | R1 MI355X | **done** | 6 (MI355X) |

### Lab container images (MI300X jumphost — confirmed 2026-08-18)

| Driver | `container.image` | Config stems |
| ------ | ----------------- | ------------ |
| `atom` | `amdaccelcloud/atom:10.0.0rc0-pytorch2.11` | `…_single`, `…_accuracy`, `…_mtp3`, W2/W3/W13 atom paths |
| `vllm_atom` | `rocm/ufb-private:vllm-0.23.0-ubuntu24.04-py3.14-prereleases-device-all-cdna-rocm7.14.0rc3-0fc695fc6-sshd` | `…_vllm_single`, `…_distributed` |
| `sglang` | `rocm/ufb-private:sglang-v0.5.12.post1-ubuntu24.04-py3.14-prereleases-device-all-rocm7.14.0rc0-497dd42881` | `…_sglang_single`, `…_sglang_distributed` |

`rocm/ufb-private` pulls need `registry` in `atom_cluster.json` (see `cvs/input/cluster_file/README.md`).

**One-time patch** (jumphost copied configs under `~/input/…`; requires `jq`):

```bash
ATOM_IMG='amdaccelcloud/atom:10.0.0rc0-pytorch2.11'
VLLM_IMG='rocm/ufb-private:vllm-0.23.0-ubuntu24.04-py3.14-prereleases-device-all-cdna-rocm7.14.0rc3-0fc695fc6-sshd'
SGLANG_IMG='rocm/ufb-private:sglang-v0.5.12.post1-ubuntu24.04-py3.14-prereleases-device-all-rocm7.14.0rc0-497dd42881'

patch_img() { jq --arg img "$2" '.container.image = $img' "$1" > "$1.tmp" && mv "$1.tmp" "$1"; }

patch_img ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_single.json "$ATOM_IMG"
patch_img ~/input/config_file/inference/atom/accuracy/mi300x_atom_deepseek-r1_fp8_accuracy.json "$ATOM_IMG"
patch_img ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_mtp3.json "$ATOM_IMG"
patch_img ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_vllm_single.json "$VLLM_IMG"
patch_img ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_sglang_single.json "$SGLANG_IMG"
```

### Prereq (every session)

```bash
cd ~/cvs
git fetch origin && git checkout hnimrama/atom_p2 && git pull
make install && source .cvs_venv/bin/activate
export TS=$(date +%Y%m%d_%H%M%S)
export CLUSTER=~/input/cluster_file/atom_cluster.json
export RESULTS=~/cvs_results
mkdir -p "$RESULTS"
```

### Run A — W1 accuracy gsm8k (+ FUNC-1/2) · ~2–4 h · do first

Validates probe fixes; closes **#45** and FUNC-1/2 lab proof on **#3**.

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/accuracy/mi300x_atom_deepseek-r1_fp8_accuracy.json \
  -k "test_launch_container or test_setup_sshd or test_discover_topology or test_model_fetch or test_openai_compatible_smoke or test_server_health or acc_warmup-conc1 or gsm8k_flex or test_teardown" \
  --html="$RESULTS/${TS}_w1-acc-gsm8k.html" --self-contained-html \
  --log-file="$RESULTS/${TS}_w1-acc-gsm8k.log" \
  --maxfail=1 -vvv -s
```

### Run A′ — W1 full accuracy (same config, all lm-eval) · ~4–8 h · chain after A passes

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/accuracy/mi300x_atom_deepseek-r1_fp8_accuracy.json \
  -k "test_launch_container or test_setup_sshd or test_discover_topology or test_model_fetch or test_openai_compatible_smoke or test_server_health or acc_warmup-conc1 or test_accuracy_eval or test_atom_quant_parity or test_teardown" \
  --html="$RESULTS/${TS}_w1-acc-full.html" --self-contained-html \
  --log-file="$RESULTS/${TS}_w1-acc-full.log" \
  --maxfail=1 -vvv -s
```

Closes **#40**, **#46**; paste scores into Comments; matrix W1 GSM8K / MMLU-PRO / HellaSwag → **Y/A**.

### Run B — M4 vLLM + SGLang perf smokes · ~30 min each

```bash
for DRIVER in vllm sglang; do
  cvs run atom \
    --cluster_file "$CLUSTER" \
    --config_file ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_${DRIVER}_single.json \
    -k "w1_1k_1k-conc128" \
    --html="$RESULTS/${TS}_w1-${DRIVER}-conc128.html" --self-contained-html \
    --log-file="$RESULTS/${TS}_w1-${DRIVER}-conc128.log" \
    -vvv -s
done
```

Closes **#1**, **#2** (lab proof; parity panel is render-only).

### Run C — W1 MTP · ~20 min

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_mtp3.json \
  -k "w1_1k_1k-conc128" \
  --html="$RESULTS/${TS}_w1-mtp3-conc128.html" --self-contained-html \
  -vvv -s
```

Closes **#4**.

### Run D — Kimi K2.7 Code perf · ~20 min · P1 workload · **MI355X only**

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/single/mi355x_atom_kimi-k2.7-code_single.json \
  -k "w13_1k_1k-conc128" \
  --html="$RESULTS/${TS}_w13-conc128.html" --self-contained-html \
  -vvv -s
```

Closes **#18** perf path (ACC-12 NIAH = separate `…_code_accuracy` run if needed).

### Run E — GPT-oss-120b MXFP4 · ~30 min

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/single/mi300x_atom_gpt-oss-120b_mxfp4_single.json \
  -k "w2_8k_1k-conc32" \
  --html="$RESULTS/${TS}_w2-conc32.html" --self-contained-html \
  -vvv -s
```

Closes **#7**.

### Run F — Qwen3.5 FP8 · ~30 min

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/single/mi300x_atom_qwen3.5-397b-a17b_fp8_single.json \
  -k "qwen_1k_8k-conc32" \
  --html="$RESULTS/${TS}_w3-conc32.html" --self-contained-html \
  -vvv -s
```

Closes **#8**.

### Run G — DeepSeek V4 Pro (atom longctx) · ~30 min · model must be cached

```bash
cvs run atom \
  --cluster_file "$CLUSTER" \
  --config_file ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-v4-pro_longctx_single.json \
  -k "v4pro_5k_1k-conc16" \
  --html="$RESULTS/${TS}_w5-v4pro-conc16.html" --self-contained-html \
  -vvv -s
```

Closes **#10** atom path; vLLM/SGLang V4 stems still need V4-capable images (optional follow-up).

### Run H — MI355X R1 · hardware gate

`mi355x_atom_deepseek-r1_fp8_single` on MI355X cluster file; closes **#6** MI355X half.

### After each pass — update tracker

1. Excel Comments: `lab validated YYYY-MM-DD` + key metric/score  
2. Matrix: flip cell **Y/P → Y/A** for that workload/metric  
3. Accuracy thresholds: if gsm8k/mmlu_pro/hellaswag pass, flip `"kind": "info"` → `"kind": "min"` in threshold JSON (separate commit)

**P1 closure:** complete — see [lab validation log](#p1-closure-sprint--pass-2026-08-25-hnimramaatom_p2) above.

---

## ATOM – FRAMEWORK PATHS (cross-compare) (#1–5)

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | --------- | --------------------------------------------------------------------------------- | -------- | ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | ATOM Path | vLLM (ROCm) – baseline engine for InferenceX parity and cross-compare cards | P1 | **Completed** | CVS M4: `mi300x_atom_deepseek-r1_fp8_vllm_single` (`driver=vllm_atom`); W2: `…_gpt-oss-120b_mxfp4_vllm_single`. Run-deck parity panel (`CVS_ATOM_PARITY_REF_JSON`). **Lab validated 2026-08-25** (P1 closure step 4). |
| 2 | ATOM Path | SGLang (ROCm) – baseline engine for InferenceX parity and cross-compare cards | P1 | **Completed** | CVS M4: `mi300x_atom_deepseek-r1_fp8_sglang_single`; W2: `…_gpt-oss-120b_mxfp4_sglang_single`. **Lab validated 2026-08-25** (P1 closure step 4). |
| 3 | ATOM Path | ATOM – InferenceX framework: atom (AiTer Optimized Model serving path) | P1 | **Completed** | `driver=atom`, `mi300x_atom_deepseek-r1_fp8_single`. **Lab validated 2026-08-25** — perf (step 1) + FUNC-1/2 (step 2). INF-6 dmesg opt-in. |
| 4 | ATOM Path | ATOM + MTP – InferenceX *-atom-mtp recipes (speculative / multi-token prediction) | P1 | **Completed** | `mi300x_atom_deepseek-r1_fp8_mtp3`, `…_mtp3_accuracy`; `test_atom_mtp_quality` (ACC-4/5/13). **Lab validated 2026-08-25** (Run C). MTP thresholds still `"kind": "info"` until calibration commit. |
| 5 | ATOM Path | ATOM-Disagg – InferenceX framework: atom-disagg (disaggregated prefill/decode) | P2 | *(blank)* | Not in atom suite — use SGLang disagg path. Wide EP + custom comms kernels. |

---

## WORKLOAD COVERAGE – ATOM recipes (#6–23)

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | -------- | ---------------------------------------------------------------------------- | -------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6 | Workload | DeepSeek R1 FP8 \| MI355X \| InferenceX framework: atom \| dsr1-fp8-mi355x-atom | P1 | **Completed** | CVS: `mi{300,355}x_atom_deepseek-r1_fp8_{single,accuracy,distributed,mtp3,baseline_sweep}`. W1 **1K/1K** TP8. **Lab validated 2026-08-25** (MI300X + MI355X, step 6). |
| 7 | Workload | GPT-oss-120b – openai/gpt-oss-120b, TP=4 (MXFP4) | P1 | **Completed** | `mi{300,355}x_atom_gpt-oss-120b_mxfp4_{single,accuracy}`; M4 `…_vllm_single` / `…_sglang_single`. **8K/1K** TP4 MXFP4. **Lab validated 2026-08-25** (step 6). |
| 8 | Workload | Qwen3.5-397B-A17B-FP8 – amd/Qwen3.5-397B-A17B-FP8, TP=8 | P1 | **Completed** | `mi{300,355}x_atom_qwen3.5-397b-a17b_fp8_single` + thresholds. **1K/8K** TP8. **Lab validated 2026-08-25** (step 6). |
| 9 | Workload | GLM 5.1 – zai-org/GLM-5.1-FP8, TP=8 (FP8) | P2 | **Completed** | `mi{300,355}x_atom_glm-5.1_{single,accuracy}`. **Lab pending** (P2 — P1 closure complete). |
| 10 | Workload | DeepSeek V4 Pro – deepseek-ai/DeepSeek-V4-Pro, TP=8 (FP4+FP8) | P1 | **Completed** | `mi{300,355}x_atom_deepseek-v4-pro_{longctx_single,vllm_single,sglang_single,distributed}`; 5000/1024; ATOM, SGLang, vLLM. **Lab validated 2026-08-25** (Run G + M4 stems). |
| 11 | Workload | DeepSeek V4 Flash – deepseek-ai/DeepSeek-V4-Flash, TP=4 (FP4+FP8) | P2 | **Completed** | `mi{300,355}x_atom_deepseek-v4-flash_single`. **Lab pending.** |
| 12 | Workload | Kimi K2.6 Thinking – uniquealexx/Kimi-K2.6-Thinking-200x, TP=4 (INT4) | P2 | **Completed** | `mi355x_atom_kimi-k2.6-thinking_{single,accuracy}` (**MI355X only**). **Lab pending.** |
| 13 | Workload | GLM 5.2 MXFP4 – amd/GLM-5.2-MXFP4, TP=8 | P2 | **Completed** | `mi{300,355}x_atom_glm-5.2-mxfp4_single`. MI355X + ATOM + vLLM parity stems shipped. **Lab pending.** |
| 14 | Workload | Kimi K2.5 MXFP4 – amd/Kimi-K2.5-MXFP4, TP=4 | P2 | **Completed** | `mi355x_atom_kimi-k2.5-mxfp4_single` (**MI355X only**). **Lab pending.** |
| 15 | Workload | Qwen 3.5 397B A17B – Qwen/Qwen3.5-397B-A17B, TP=8 (FP8) | P2 | **Completed** | `mi{300,355}x_atom_qwen3.5-397b-a17b_single` (BF16); distinct from #8 amd FP8 variant. **Lab pending.** |
| 16 | Workload | GLM 5.2 – zai-org/GLM-5.2-FP8, TP=8 (FP8) | P2 | **Completed** | `mi{300,355}x_atom_glm-5.2-fp8_single`. **Lab pending.** |
| 17 | Workload | GLM 5.2 – zai-org/GLM-5.2, TP=8 (MXFP4) | P2 | **Completed** | `mi{300,355}x_atom_glm-5.2_single`. MI355X. **Lab pending.** |
| 18 | Workload | Kimi-K2.7-Code – moonshotai/Kimi-K2.7-Code, TP=8 (MXFP4) | P1 | **Completed** | `mi355x_atom_kimi-k2.7-code_{single,longctx_single,code_accuracy}` (**MI355X only**). ACC-12 NIAH on accuracy stem. **Lab validated 2026-08-25** (step 5). |
| 19 | Workload | MiniMax-M3 – MiniMaxAI/MiniMax-M3 (BF16) | P2 | **Completed** | `mi{300,355}x_atom_minimax-m3_single`. **Lab pending.** |
| 20 | Workload | Qwen3.5-397B-A17B-MXFP4 – amd/Qwen3.5-397B-A17B-MXFP4, TP=8 | P2 | **Completed** | `mi{300,355}x_atom_qwen3.5-397b-a17b-mxfp4_single`. **Lab pending.** |
| 21 | Workload | Mistral Large 3 – mistralai/Mistral-Large-3-675B-Instruct-2512, TP=8 (FP8) | P2 | **Completed** | `mi{300,355}x_atom_mistral-large-3_single`. **Lab pending.** |
| 22 | Workload | DeepSeek-R1-0528-MXFP4 – amd/DeepSeek-R1-0528-MXFP4, TP=8 MXFP4 | P2 | **Completed** | `mi{300,355}x_atom_deepseek-r1_mxfp4_{single,accuracy}`. MI355X. **Lab pending.** |
| 23 | Workload | MiMo-v2.5-Pro – XiaomiMiMo/MiMo-V2.5-Pro, TP=8 (BF16) | P2 | **Completed** | `mi{300,355}x_atom_mimo-v2.5-pro_single`. **Lab pending.** |

---

## PERFORMANCE BENCHMARK METRICS (#24–37)

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | ----------- | ----------------------------------------------------------------------- | -------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| 24 | Performance | Throughput per GPU – total tokens/sec (tput_per_gpu) | P1 | **Completed** | **Lab validated 2026-08-18** — `client.per_gpu_throughput` ~6894 total tok/s cluster in W1 smoke artifact. |
| 25 | Performance | Output throughput per GPU – decode tokens/sec/GPU (output_tput_per_gpu) | P1 | **Completed** | **Lab validated 2026-08-18** — ~3445 output tok/s/GPU in W1 smoke. |
| 26 | Performance | TTFT – mean & p99 (ms) | P1 | **Completed** | **Lab validated 2026-08-18** — mean TTFT ~564 ms, p99 ~4793 ms (W1 smoke). |
| 27 | Performance | TPOT – mean & p95 (ms) | P1 | **Completed** | **Lab validated 2026-08-18** — mean TPOT ~35 ms, p99 ~38 ms (W1 smoke). |
| 28 | Performance | Prefill latency – p50 / p95 (ms) | P2 | *(blank)* | Not emitted separately from TTFT on `driver=atom`. |
| 29 | Performance | End-to-end latency – mean / p95 / p99 (ms) | P1 | **Completed** | `client.mean_e2el_ms`, p95/p99 tails — emitted in artifact; gate optional. **Lab validated 2026-08-18** (record tier). |
| 30 | Performance | Latency vs load – P95 & P99 at each QPS/concurrency step | P2 | **Completed** | `*_baseline_sweep` (14 cells); sweep knee in report. **Lab pending** on W1 trim/full sweep. |
| 31 | Performance | Goodput – successful requests / total requests under load | P1 | **Completed** | `client.goodput` when finite `request_rate`; record-only on W1 inf rate. **Lab validated 2026-08-18**. |
| 32 | Performance | Scaling efficiency % – multi-GPU / multi-node vs 1× reference | P2 | **Completed** | `*_distributed`; `scaling.efficiency_pct`. IB/UE fabric in run card + `test_discover_topology`. **Lab pending.** |
| 33 | Performance | Peak GPU memory – max allocated / reserved (MB) | P2 | **Completed** | **INF-7:** `platform.gpu_metrics_poll` → `gpu.peak_gpu_memory_mb`. Emitted on W1 perf smoke; **threshold calibration pending**. |
| 34 | Performance | KV cache memory footprint (GB) at target batch × sequence | P2 | *(blank)* | No ATOM KV telemetry parser yet. |
| 35 | Performance | Request success rate & error mix | P2 | **Completed** | `client.success_rate`, `client.failed`. **INF-6:** optional `platform.dmesg_scan` → `test_verify_dmesg`. |
| 36 | Performance | Model load time (s) + load memory (MB) – cold start | P2 | **Completed** | `gpu.model_load_s`, `gpu.model_load_memory_mb` when poll enabled; `server.model_cache_bytes`. **Lab pending.** |
| 37 | Performance | Time-to-ready — server (container start → readiness regex match) | P2 | **Completed** | `server.time_to_ready_s` lifecycle metrics. **Lab pending.** |

---

## OPTIONAL QUALITY GATES (#38–39)

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | -------- | --------------------------------------------------------------------------------- | -------- | ----------------- | --------------------------------------------------------------------------------------------------------- |
| 38 | Quality | MTP acceptance rate / degenerate-spec decode checks (chat-formatted prompts only) | P2 | **Completed** | ACC-4/5/13 via `test_atom_mtp_quality` on `*_mtp3`; `"kind": "info"` until lab. W3/W4/W7/W15 MTP recipes. **Lab pending.** |
| 39 | Quality | Quantization output parity – FP8/FP4 vs BF16 reference | P2 | **Completed** | **ACC-7:** `quant_parity` + `test_atom_quant_parity` on W1 `mi300x_atom_deepseek-r1_fp8_accuracy`. **Lab validated 2026-08-25** (P1 closure step 3). BF16 reference pairing optional. |

---

## ACCURACY BENCHMARK METRICS (#40–50)

| # | Category | Test / Metric | Priority | Automation Status | Comments |
| --- | ----------------------- | ---------------------------------------------------------------- | -------- | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 40 | MMLU-PRO | Refined MMLU, 10 choices; Accuracy % (5-shot) | P1 | **Completed** | ACC-15; lm-eval `mmlu_pro` on W1 `mi300x_atom_deepseek-r1_fp8_accuracy`. **Lab validated 2026-08-25** (step 3); flip info → min when calibrating gates. |
| 41 | BBH | Big Bench Hard; Normalized accuracy % (3-shot) | P2 | **Completed** | ACC-16; lm-eval `bbh` on W1 accuracy stem; info threshold. **Lab pending.** |
| 42 | MATH Level 5 | High-school competition math; Exact match % (4-shot) | P2 | **Completed** | ACC-11; `hendrycks_math` on W7 `…_thinking_accuracy` (Level 5 metadata). **Lab pending.** |
| 43 | GPQA | Graduate-level science Q&A; Normalized accuracy % (0-shot) | P2 | *(blank)* | Gated HF dataset — not wired in CVS. |
| 44 | MuSR | Multistep soft reasoning; Normalized accuracy % (0-shot) | P2 | **Completed** | ACC-17; lm-eval `musr` on W1 accuracy stem; info threshold. **Lab pending.** |
| 45 | GSM8K | Grade-school math; Exact-match accuracy % | P1 | **Completed** | ACC-1..3; lm-eval on `mi300x_atom_deepseek-r1_fp8_accuracy`; gate ≥ **0.94** flexible-extract. **Lab validated 2026-08-25** (step 2). |
| 46 | HellaSwag | Commonsense sentence completion; Accuracy % | P1 | **Completed** | ACC-14; lm-eval `hellaswag` 0-shot. **Lab validated 2026-08-25** (step 3); flip info → min when calibrating gates. |
| 47 | MMLU | Legacy MMLU, 57 subjects; Accuracy % | P2 | **Completed** | ACC-6 scaffold on W3 `glm-5.1_accuracy`; prefer #40 MMLU-PRO for P1. **Lab pending.** |
| 48 | ARC-Challenge | AI2 Reasoning Challenge; Accuracy % | P2 | **Completed** | ACC-18; lm-eval `arc_challenge` on W1 accuracy stem. **Lab pending.** |
| 49 | WinoGrande | Commonsense pronoun resolution; Accuracy % | P2 | **Completed** | ACC-19; lm-eval `winogrande` on W1 accuracy stem. **Lab pending.** |
| 50 | Scale Parity – Accuracy | Same model/weights → scores match 1 GPU / multi-GPU / multi-node | P2 | **Completed** | `mi300x_atom_deepseek-r1_fp8_distributed_accuracy`; `CVS_ATOM_SCALE_ACCURACY_REF_JSON` / scale_accuracy report panel. **Lab pending.** |

---

## INFRA / CROSS-CUTTING (not numbered in Excel — map to Comments)

These items **do not get their own rows** in the Excel sheet. Copy the text into **Comments** on the row listed.

| Item | Priority | Automation Status | Map to Excel row # | Comments (paste into sheet) |
| ------------------------------ | -------- | ----------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| INF-6 time-bounded dmesg scan | — | **Completed** | **#3**, **#35** | `platform.dmesg_scan: true` → `test_verify_dmesg` (opt-in) |
| INF-7 GPU metrics poll | — | **Completed** | **#33** | `platform.gpu_metrics_poll` wired; W1 perf smoke emitted `gpu.peak_gpu_memory_mb`. **Threshold calibration pending.** |
| Framework parity report panels | — | **Completed** | **#1**, **#2** | M4 run-deck: `CVS_ATOM_PARITY_REF_JSON`; `compare.vllm.*` / `compare.sglang.*` panels (render-only) |
| FUNC-1 API smoke | — | **Completed** | **#3**, **#45** | `test_openai_compatible_smoke`. **Lab validated 2026-08-25** (P1 closure step 2). |
| FUNC-2 health check | — | **Completed** | **#3**, **#45** | `functional.health_check: true` → `test_server_health`. **Lab validated 2026-08-25** (step 2). |
| ACC-7 quant parity probe | — | **Completed** | **#39** | `quant_parity` + `test_atom_quant_parity` on W1 accuracy variant. **Lab validated 2026-08-25** (step 3). |
| ACC-12 NIAH long-context | — | **Completed** | **#18** | `…_code_accuracy` + `test_atom_long_context_accuracy`. **Lab validated 2026-08-25** (step 5). |

---

## P1 closure checklist — **ALL PASS (2026-08-25)**

| Step | Lab run | Status | Rows closed |
| ---- | ----------------------------------------------------------------------- | ------ | -------------------------------------------------- |
| 1 | Perf smoke: `mi300x_atom_deepseek-r1_fp8_single`, `-k w1_1k_1k-conc128` | **PASS** | **#3**, **#24–27**, **#29**, **#31**; partial **#33** |
| 2 | Accuracy gsm8k: `mi300x_atom_deepseek-r1_fp8_accuracy`, `-k gsm8k_flex` | **PASS** | **#45**; FUNC-1/2 on **#3** |
| 3 | Full W1 accuracy (all lm-eval tasks) | **PASS** | **#40**, **#46**; optional threshold calibration |
| 4 | M4 triple: `_single` / `_vllm_single` / `_sglang_single` | **PASS** | **#1**, **#2** |
| 5 | Kimi K2.7 lab (MI355X) | **PASS** | **#18** |
| 6 | GPT-oss / Qwen / MI355X R1 (perf smokes only) | **PASS** | **#7**, **#8**, **#6** perf paths — not W2 `…_mxfp4_accuracy` gsm8k |

**Optional follow-up (not blocking P1 closure):** flip accuracy threshold `"kind": "info"` → `"min"` with measured scores; enable `enforce_thresholds: true` on MI355X after calibration.

---

## Summary counts (for Excel footer — 2026-08-25, P1 closure complete)

**Framework + metric rows (#1–50):**

| Status | Count (#1–50) | Notes |
| ----------------------- | ------------- | --------------------------------------------------------------------- |
| **Completed** | 46 | All wired stems + test hooks; P1 rows also **lab validated** |
| **In Progress** | 0 | — |
| **Blank / Not started** | 4 | #5 (disagg), #28 (prefill), #34 (KV cache), #43 (GPQA gated HF) |

**P1 rows only (18 total in Excel):** #1–4, #6–8, #10, #18, #24–27, #29, #31, #40, #45–46

| P1 metric | Value |
| --------------------------------------- | --------------------------------------------------------------------- |
| # of P1 | 18 |
| # of P1 **Completed** (automation) | **18** (100%) |
| # of P1 **lab validated** | **18** (100%) — P1 closure checklist **all pass**, 2026-08-25 |
| % of P1 automation closed | **100%** |
| % of P1 lab closed (target ≥80%) | **100%** ✓ |

**Workload config stems (automation):**

| Metric | Value |
| ------ | ----- |
| Unique config stems | **61** |
| Config + threshold JSON pairs | **122** |
| P1 workload rows lab-validated | **#6–8, #10, #18** (2026-08-25) |
| P2 workload rows (#9–23) | Automation **Completed**; lab **pending** |

*Recalculate footer after each lab milestone. Paste lab date + pass/fail into **Comments** when flipping rows.*

---

## Changelog

| Date | Summary |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-08-25 | Fix #39 lab status; W2 GSM8K matrix → Y/P (Run E perf-only); P1 closure 18/18 |
| 2026-08-25 | **P1 closure checklist all pass** — 18/18 P1 rows lab-validated; matrix Y/A updated for P1 workloads |
| 2026-08-25 | Regenerated for `hnimrama/atom_p2` @ `682a61a1`; 61 stems / 122 JSON |
| 2026-08-18 | Automation pass: flip wired rows **Completed** (46/50); **In Progress** only for unwired (#5, #28, #34, #43); P1 automation 18/18 |
| 2026-08-18 | Post jumphost lab: W1 perf smoke **PASS** → **#3**, **#24–27** Completed; accuracy FUNC-1 fail + probe fixes noted |
| 2026-08-18 | V4 Pro (#10) automation complete: longctx + vllm + sglang + distributed stems (mi300x/mi355x) |
| 2026-08-11 | Initial cheat sheet |

---

## Atom Matrix

Workload × benchmark coverage for CVS `cvs run atom`. Updated **2026-08-25** — P1 workloads/metrics flipped to **Y/A** after closure sprint.

**Cell codes** (matrix ≠ Excel Automation Status — use this crosswalk when copying to Excel):

| Code | Meaning | Excel Automation Status equivalent |
| ------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| **Y/A** | CVS harness wired **and** lab validated | **Completed** + `lab validated 2026-08-25` in Comments |
| **Y/P** | CVS harness wired; lab pending or threshold calibration open | **Completed** + `lab pending` in Comments |
| **--** | Not in CVS for this workload / metric (see [No coverage](#no-coverage-reason)) | *(blank)* |

**Matrix roll-up:** **Y/A** = P1 workloads + W1 accuracy core (lab 2026-08-25); **Y/P** = P2 automation wired, lab pending; **--** = unwired by design.

### Workload legend (InferenceX / ATOM)

| Code | Workload | CVS stem pattern | P |
| ---- | ------------------------------------------------------ | -------------------------------------------------------------------------- | --- |
| W1 | DeepSeek R1 FP8 | `mi{300,355}x_atom_deepseek-r1_fp8_{single,accuracy,distributed,baseline_sweep,mtp3,vllm_single,sglang_single}` | P1 |
| W2 | GPT-oss-120b MXFP4 TP4 | `mi{300,355}x_atom_gpt-oss-120b_mxfp4_{single,accuracy,vllm_single,sglang_single}` | P1 |
| W3 | Qwen3.5-397B-A17B-FP8 TP8 | `mi{300,355}x_atom_qwen3.5-397b-a17b_fp8_single` | P1 |
| W4 | GLM 5.1 FP8 TP8 | `mi{300,355}x_atom_glm-5.1_{single,accuracy}` | P2 |
| W5 | DeepSeek V4 Pro FP4+FP8 TP8 | `mi{300,355}x_atom_deepseek-v4-pro_{longctx_single,vllm_single,sglang_single,distributed}` | P1 |
| W6 | DeepSeek V4 Flash FP4+FP8 TP4 | `mi{300,355}x_atom_deepseek-v4-flash_single` | P2 |
| W7 | Kimi K2.6 Thinking INT4 TP4 | `mi355x_atom_kimi-k2.6-thinking_{single,accuracy}` | P2 |
| W8 | GLM 5.2 MXFP4 TP8 | `mi{300,355}x_atom_glm-5.2-mxfp4_single` | P2 |
| W9 | Kimi K2.5 MXFP4 TP4 | `mi355x_atom_kimi-k2.5-mxfp4_single` | P2 |
| W10 | Qwen3.5-397B-A17B BF16 TP8 | `mi{300,355}x_atom_qwen3.5-397b-a17b_single` | P2 |
| W11 | GLM 5.2 FP8 TP8 | `mi{300,355}x_atom_glm-5.2-fp8_single` | P2 |
| W12 | GLM 5.2 MXFP4 TP8 | `mi{300,355}x_atom_glm-5.2_single` | P2 |
| W13 | Kimi-K2.7-Code MXFP4 TP8 | `mi355x_atom_kimi-k2.7-code_{single,longctx_single,code_accuracy}` | P1 |
| W14 | MiniMax-M3 BF16 | `mi{300,355}x_atom_minimax-m3_single` | P2 |
| W15 | Qwen3.5-397B-A17B-MXFP4 TP8 | `mi{300,355}x_atom_qwen3.5-397b-a17b-mxfp4_single` | P2 |
| W16 | Mistral Large 3 FP8 TP8 | `mi{300,355}x_atom_mistral-large-3_single` | P2 |
| W17 | DeepSeek-R1-0528-MXFP4 TP8 | `mi{300,355}x_atom_deepseek-r1_mxfp4_{single,accuracy}` | P2 |
| W18 | MiMo-v2.5-Pro BF16 TP8 | `mi{300,355}x_atom_mimo-v2.5-pro_single` | P2 |

### Performance metrics

| Benchmark Workload | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 | W14 | W15 | W16 | W17 | W18 |
| ------------------------------ | ------- | ------- | ------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
| Throughput / GPU (total tok/s) | **Y/A** | **Y/A** | **Y/A** | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P |
| TTFT (Time to First Token) | **Y/A** | **Y/A** | **Y/A** | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P |
| TPOT (Time Per Output Token) | **Y/A** | **Y/A** | **Y/A** | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P |
| Prefill Latency | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| End-to-End Request Latency | **Y/A** | **Y/A** | **Y/A** | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P |
| Latency vs Load Curve | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Scaling Efficiency % | Y/P | -- | -- | -- | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Peak GPU Memory | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Goodput | **Y/A** | **Y/A** | **Y/A** | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | Y/P | **Y/A** | Y/P | Y/P | Y/P | Y/P | Y/P |
| Quantization Output Parity | **Y/A** | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |

*P1 perf **Y/A** = P1 closure sprint 2026-08-25 (W1–W3, W5, W13 perf smokes). W1 quant parity **Y/A** = step 3 on W1 `*_accuracy` only (see #39).*

### Accuracy benchmarks

| Benchmark Workload | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 | W14 | W15 | W16 | W17 | W18 |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MMLU-PRO | **Y/A** | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| BBH | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| MATH Level 5 | -- | -- | -- | -- | -- | -- | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| GPQA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| MuSR | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| GSM8K | **Y/A** | Y/P | -- | Y/P | -- | -- | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | Y/P | -- |
| HellaSwag | **Y/A** | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| MMLU | -- | -- | -- | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| ARC-Challenge | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| WinoGrande | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Scale Parity – Accuracy | Y/P | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |

*W1 GSM8K / MMLU-PRO / HellaSwag **Y/A** = P1 closure step 2–3 on `mi300x_atom_deepseek-r1_fp8_accuracy`, 2026-08-25. W2 GSM8K **Y/P** = step 6 ran Run E perf (`…_mxfp4_single`) only — gsm8k needs separate `…_mxfp4_accuracy` job. W13 uses HumanEval/MBPP on `…_code_accuracy` + ACC-12 NIAH (not gsm8k matrix rows).*

### No coverage reason

| Metric / benchmark | Why `--` |
| ----------------------------------- | ---------------------------------------------------------------------------------------- |
| Prefill Latency (#28) | Not emitted separately from TTFT on `driver=atom` |
| KV Cache Memory Footprint (#34) | No ATOM KV telemetry parser in CVS |
| GPQA (#43) | Gated HF dataset — not wired in CVS |
| ATOM-Disagg (#5) | Use SGLang disagg suite; no atom driver mode |
| Latency vs Load (W2–W18) | Only W1 ships `*_baseline_sweep` today |
| Kimi W7/W9/W13 on MI300X | Kimi ATOM stems are **MI355X-only** (Triton MoE shuffle lacks gfx942) |
| W5 accuracy columns | No V4 Pro `*_accuracy` stem yet |

---

## Related repo docs

- [cvs/input/config_file/inference/atom/README.md](../cvs/input/config_file/inference/atom/README.md) — config stem inventory + lab commands
- [cvs/tests/inference/atom/README.md](../cvs/tests/inference/atom/README.md) — suite lifecycle + quick start
- [cvs/lib/report/README.md](../cvs/lib/report/README.md) — Run Deck + parity panels
