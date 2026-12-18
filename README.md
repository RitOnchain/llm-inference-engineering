<div align="center">

<p align="center"><a href="https://github.com/RitOnchain/llm-inference-engineering"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/llm-banner-dark.png"><img alt="LLM Inference Engineering. 0 to Frontier scale, the entire playbook." src="assets/llm-banner-light.png" width="100%"></picture></a></p>

Start from zero. Build up to the systems that run the largest AI models. Free, in 36 chapters.

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

[![Parts](https://img.shields.io/badge/parts-7-d97757?style=flat-square)](#-contents) [![Sections](https://img.shields.io/badge/sections-36-d97757?style=flat-square)](#-contents) [![Formulas](https://img.shields.io/badge/formula_boxes-22-d97757?style=flat-square)](formulas.md) [![Worked examples](https://img.shields.io/badge/worked_examples_checked-38-d97757?style=flat-square)](calculators/README.md) [![Animations](https://img.shields.io/badge/animations-6-d97757?style=flat-square)](#-see-it-move) [![Explain buttons](https://img.shields.io/badge/explain_buttons-430-d97757?style=flat-square)](#-how-the-buttons-work) [![Stars](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=flat-square&logo=github&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering/stargazers)

[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🧭 The path](#-the-path-0--100)** &nbsp;·&nbsp; **[📚 Contents](#-contents)** &nbsp;·&nbsp; **[🧮 Formulas](formulas.md)** &nbsp;·&nbsp; **[📖 Glossary](glossary.md)** &nbsp;·&nbsp; **[📋 Cheat sheets](cheat-sheets.md)** &nbsp;·&nbsp; **[🎯 Interview prep](part-6-mastery-and-career/6.3-interview-mastery.md)**

<sub>⭐ If this helps you learn, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for more.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-explore-dark.png"><img alt="AI Trader Library, supported by quants.md. Explore now" src="assets/sponsors/quants-explore-light.png" width="100%"></picture></a>

</div>

---

## 📘 What is this?

> ### The 0 → Frontier Scale playbook for LLM inference engineering.

A complete, self-contained handbook on how large language models are served in production. It starts at absolute zero and takes you all the way to running frontier-scale systems.

**What it covers:** the maths from first principles, GPU architecture, how serving engines work inside, quantization and number formats, speculative decoding, CUDA and Triton kernels, large Mixture-of-Experts clusters, split prefill and decode serving, cost per token, fixing production incidents, and a full career plan.

It is written for two kinds of reader:

- **You are new.** Start at Part 0. Every button on every page asks Claude or ChatGPT to explain that exact thing in simple words.
- **You already build ML systems.** Jump to the part you need, or use the [formulas](formulas.md), [cheat sheets](cheat-sheets.md) and [calculators](calculators/README.md).

### How to use it

This document is engineered to be completely self-contained. If you have zero prior background in linear algebra, probability, computer arithmetic, or GPU programming, start at Part 0: every symbol, bit layout, matrix dimension, and hardware constant is derived from scratch with worked numerical examples. If you already know deep learning fundamentals and want to master frontier serving systems, GPU kernels, Wide-EP Mixture-of-Experts clusters, disaggregated prefill-decode orchestration, and production SLO economics, progress sequentially through Parts I–VI.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22LLM%20inference%20engineering%3A%20the%20big%20picture%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22First-Principles%20Mathematics%2C%20GPU%20Architecture%2C%20Serving%20Engine%20Internals%2C%20Quantization%20%26%20Numerics%2C%20Speculative%20Decoding%2C%20CUDA%20%26%20Triton%20Kernel%20Engineering%2C%20Wide-EP%20MoE%20Clusters%2C%20Disaggregated%20Serving%2C%20Unit%20Economics%2C%20Production%20Triage%2C%20and%20Complete%20Career%20Curriculum%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22LLM%20inference%20engineering%3A%20the%20big%20picture%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22First-Principles%20Mathematics%2C%20GPU%20Architecture%2C%20Serving%20Engine%20Internals%2C%20Quantization%20%26%20Numerics%2C%20Speculative%20Decoding%2C%20CUDA%20%26%20Triton%20Kernel%20Engineering%2C%20Wide-EP%20MoE%20Clusters%2C%20Disaggregated%20Serving%2C%20Unit%20Economics%2C%20Production%20Triage%2C%20and%20Complete%20Career%20Curriculum%22)

---

## 💬 How the buttons work

You do not need an engineering degree to read this. Under every section, sub-topic, formula, worked example, table, diagram, drill and project there are two buttons:

| Button | What it does |
|---|---|
| ![Claude](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white) | Opens Claude with a ready-made prompt asking it to explain that exact thing in very simple words |
| ![ChatGPT](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square) | Opens ChatGPT with the same prompt |

The prompt already contains the topic and the text you are reading, and tells the AI you are a beginner. You only press Enter. Other buttons you will see: **Quiz me**, **Explain this formula**, **Walk me through it**, **Explain this diagram**, **Check my answer**, **Help me build this** and **Mock interview me**.

Try one now:

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Why%20is%20reading%20a%20prompt%20fast%20but%20writing%20an%20answer%20slow%20in%20an%20LLM%3F%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Prefill%20processes%20all%20prompt%20tokens%20in%20parallel%20and%20is%20limited%20by%20compute.%20Decode%20generates%20one%20token%20at%20a%20time%20and%20is%20limited%20by%20memory%20bandwidth.%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Why%20is%20reading%20a%20prompt%20fast%20but%20writing%20an%20answer%20slow%20in%20an%20LLM%3F%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Prefill%20processes%20all%20prompt%20tokens%20in%20parallel%20and%20is%20limited%20by%20compute.%20Decode%20generates%20one%20token%20at%20a%20time%20and%20is%20limited%20by%20memory%20bandwidth.%22)

---

## 🎬 See it move

Six ideas are easier to see than to read, so they are animated inside their sections.

<img src="assets/animations/speculative-decoding.gif" alt="Animation: speculative decoding drafts four tokens, verifies them in one pass and commits them" width="100%">

| Animation | Section |
|---|---|
| ▶ One read of the weights makes 1 token for a single user, or 512 tokens for a batch. | [0.1 Linear Algebra from Zero: Scalars, Vectors, Matrices, GEMV vs. GEMM](part-0-foundations/0.1-linear-algebra.md) |
| ▶ Prefill reads the whole prompt in one pass. Decode writes one token at a time and re-reads the KV cache every step. | [1.2 Autoregressive Generation Mechanics: Prefill vs. Decode](part-1-inference-physics/1.2-prefill-vs-decode.md) |
| ▶ Without chunking, one long prompt freezes every other user. With chunked prefill, tokens keep flowing. | [2.2 Batching Evolution: Static → Continuous → Chunked Prefill](part-2-serving-engines/2.2-batching-and-chunked-prefill.md) |
| ▶ KV memory is handed out in small blocks, anywhere in the pool, and reused when a request ends. | [2.3 Virtualized KV Memory: PagedAttention & vAttention](part-2-serving-engines/2.3-pagedattention-and-vattention.md) |
| ▶ A small model drafts four tokens, the big model checks them in one pass, and the result is exactly what the big model would write. | [3.3 Speculative Decoding: From First Principles to 2026 Frontier](part-3-quantization-and-speculation/3.3-speculative-decoding.md) |
| ▶ Prefill GPUs read prompts, hand the KV cache over, and decode GPUs stream the answer. | [5.3 Disaggregated Prefill–Decode (PD) Serving & Heterogeneous GPU Lifecycles](part-5-distributed-and-production/5.3-disaggregated-prefill-decode.md) |

---

## 🧭 The path: 0 → 100

| **Part** | **Progression** | **Core Engineering Scope** |
|---|---|---|
| **[Part 0](part-0-foundations/README.md)** | Absolute Zero → 1 | Linear algebra (GEMV/GEMM/2MNK), probability & safe softmax, IEEE-754 & FP8/FP4 bit math, full Transformer/RoPE/MLA/MoE equations, Roofline & queueing theory |
| **[Part I](part-1-inference-physics/README.md)** | 1 → 15 | Role of an LLM inference engineer, prefill vs. decode physics, TTFT/TPOT/ITL/Goodput SLOs, Hopper vs. Blackwell hardware, KV cache scaling & compression |
| **[Part II](part-2-serving-engines/README.md)** | 15 → 35 | Serving engine lifecycle, continuous batching & chunked prefill, PagedAttention & RadixAttention, hierarchical KV pools, grammar-constrained decoding, vLLM/SGLang/TRT-LLM |
| **[Part III](part-3-quantization-and-speculation/README.md)** | 35 → 55 | Production quantization (BF16/FP8/W4A16/NVFP4/MXFP4), GPTQ/AWQ/SmoothQuant/SpinQuant/Marlin, lossless speculative decoding, EAGLE-3, MTP, tree verification |
| **[Part IV](part-4-gpu-kernels/README.md)** | 55 → 75 | CUDA execution model, FlashAttention 1–4 (online softmax, TMA, WGMMA), FlashDecoding/FlashInfer, Triton vs. CUTLASS/CuTe, CUDA Graphs, nsys & ncu profiling |
| **[Part V](part-5-distributed-and-production/README.md)** | 75 → 100 | TP/PP/CP/DP-Attention, Wide & Elastic Expert Parallelism, DeepEP All-to-All, Disaggregated P/D & heterogeneous GPU lifecycles, KV-aware routing, unit economics, incident playbooks |
| **[Part VI](part-6-mastery-and-career/README.md)** | Mastery & Career | 6-stage self-study curriculum, 12 progressive hands-on engineering projects, and Chief-Scientist interview drills with worked numerical solutions |

<img src="assets/figures/figure-9.png" alt="Six-stage progression from absolute zero fundamentals to frontier distributed clusters, production reliability and unit economics" width="100%">

<sub>The full 26-week plan is in [6.1 The 6-Stage 0-to-100 Self-Study Curriculum](part-6-mastery-and-career/6.1-curriculum.md).</sub>

---

## 📚 Contents

### [Part 0 · Foundations](part-0-foundations/README.md) <sub>Absolute Zero → 1</sub>

| # | Section | Inside |
|---|---|---|
| **0.1** | **[Linear Algebra from Zero: Scalars, Vectors, Matrices, GEMV vs. GEMM](part-0-foundations/0.1-linear-algebra.md)** | Scalars, Vectors, Matrices, and Tensors · The Dot Product: Measuring Alignment Between Two Vectors · Matrix-Vector (GEMV) vs. Matrix-Matrix (GEMM) Multiplication & The 2MNK Law |
| **0.2** | **[Probability, Information Theory & Sampling Mathematics](part-0-foundations/0.2-probability-and-sampling.md)** | Softmax, Numerical Overflow, and Online Safe Softmax · Temperature, Top-K, Top-P (Nucleus), and Min-P Sampling · Cross-Entropy, Perplexity, and KL Divergence (Quantization Quality Metrics) · Complete Mathematical Proof: Why Speculative Rejection Sampling Is 100% Lossless |
| **0.3** | **[Computer Numbers & Floating-Point Arithmetic from Zero](part-0-foundations/0.3-floating-point-and-quantization-math.md)** | IEEE-754 Floating-Point Anatomy: Sign, Exponent, and Mantissa · Quantization Equations: Symmetric, Affine, and Microscaling (MXFP4 / NVFP4) |
| **0.4** | **[Transformer Architecture Mathematics from Scratch](part-0-foundations/0.4-transformer-math.md)** | 1. Tokenization & Embedding Lookup · 2. LayerNorm vs. RMSNorm · 3. Rotary Position Embeddings (RoPE) · 4. Scaled Dot-Product Attention, MHA, GQA, MQA, and Multi-Head Latent Attention (MLA) · 5. SwiGLU Feed-Forward Network & Mixture-of-Experts (MoE) Routing Math |
| **0.5** | **[Hardware, Roofline, Collective Communication & Queueing Mathematics](part-0-foundations/0.5-hardware-roofline-and-queueing.md)** | The Roofline Model & Critical Batch Size Derivation · Exact KV Cache Memory Formula · Distributed Collective Communication Volume Equations · Queueing Theory & Little's Law for Production Capacity Planning |

### [Part I · Inference Physics](part-1-inference-physics/README.md) <sub>1 → 15</sub>

| # | Section | Inside |
|---|---|---|
| **1.1** | **[What an LLM Inference Engineer Actually Does](part-1-inference-physics/1.1-what-an-inference-engineer-does.md)** | — |
| **1.2** | **[Autoregressive Generation Mechanics: Prefill vs. Decode](part-1-inference-physics/1.2-prefill-vs-decode.md)** | Exact Per-Token FLOPs & Memory Traffic Breakdown |
| **1.3** | **[Core Serving Metrics, SLOs, and Goodput](part-1-inference-physics/1.3-serving-metrics-and-goodput.md)** | — |
| **1.4** | **[GPU Hardware Architecture for Inference: Hopper vs. Blackwell](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md)** | Architectural Shifts from Hopper (H100/H200) to Blackwell (B200/GB200/GB300) |
| **1.5** | **[The Roofline Model in Practice](part-1-inference-physics/1.5-roofline-in-practice.md)** | — |
| **1.6** | **[KV Cache Architecture, Scaling & Compression](part-1-inference-physics/1.6-kv-cache.md)** | Architectural KV Reduction Techniques |

### [Part II · Serving Engines](part-2-serving-engines/README.md) <sub>15 → 35</sub>

| # | Section | Inside |
|---|---|---|
| **2.1** | **[Full Request Lifecycle Inside a Production Serving Engine](part-2-serving-engines/2.1-request-lifecycle.md)** | — |
| **2.2** | **[Batching Evolution: Static → Continuous → Chunked Prefill](part-2-serving-engines/2.2-batching-and-chunked-prefill.md)** | — |
| **2.3** | **[Virtualized KV Memory: PagedAttention & vAttention](part-2-serving-engines/2.3-pagedattention-and-vattention.md)** | How PagedAttention Works (OS Virtual Memory Applied to GPU HBM) |
| **2.4** | **[Prefix Caching, RadixAttention & Cluster-Wide Hierarchical KV Pools](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md)** | Block-Hash Prefix Caching vs. RadixAttention · Breaking Cache Islands: Hierarchical & Cluster-Wide KV Pooling |
| **2.5** | **[Zero-Overhead Constrained Decoding & Structured Outputs](part-2-serving-engines/2.5-constrained-decoding.md)** | — |
| **2.6** | **[Architectural Comparison of Modern Serving Engines](part-2-serving-engines/2.6-serving-engines-compared.md)** | — |

### [Part III · Quantization & Speculation](part-3-quantization-and-speculation/README.md) <sub>35 → 55</sub>

| # | Section | Inside |
|---|---|---|
| **3.1** | **[Production Quantization: The Minimum Viable Baseline & Precision Landscape](part-3-quantization-and-speculation/3.1-production-quantization.md)** | — |
| **3.2** | **[Post-Training Quantization (PTQ) Algorithms & Outlier Mathematics](part-3-quantization-and-speculation/3.2-ptq-algorithms.md)** | 1. GPTQ & MR-GPTQ (Second-Order Hessian Error Compensation) · 2. AWQ (Activation-Aware Weight Quantization) · 3. SmoothQuant & SpinQuant / QuaRot (Suppressing Activation Outliers) · 4. Dequantization-Fused Kernels (Marlin Principles) · 5. Quantization Calibration & Regression Testing Checklist |
| **3.3** | **[Speculative Decoding: From First Principles to 2026 Frontier](part-3-quantization-and-speculation/3.3-speculative-decoding.md)** | Exact Speedup Formula & The Batch-Size Wall · Evolution of Drafting Architectures (2024 → 2026 Frontier) · Tree-Based Verification & Speculative Constrained Decoding |
| **3.4** | **[Pruning, Distillation & Architecture-Level Acceleration](part-3-quantization-and-speculation/3.4-pruning-and-distillation.md)** | — |

### [Part IV · GPU Kernels](part-4-gpu-kernels/README.md) <sub>55 → 75</sub>

| # | Section | Inside |
|---|---|---|
| **4.1** | **[The CUDA Execution Model for Inference Engineers](part-4-gpu-kernels/4.1-cuda-execution-model.md)** | — |
| **4.2** | **[FlashAttention Evolution (FA1 → FA2 → FA3 → FA4)](part-4-gpu-kernels/4.2-flashattention.md)** | The Core Algorithm: SRAM Tiling + Online Safe Softmax |
| **4.3** | **[Decode-Specific Attention Kernels: FlashDecoding, PagedAttention & FlashInfer](part-4-gpu-kernels/4.3-decode-attention-kernels.md)** | — |
| **4.4** | **[Triton vs. CUTLASS/CuTe vs. Raw CUDA/PTX & Kernel Fusion](part-4-gpu-kernels/4.4-triton-cutlass-and-kernel-fusion.md)** | Why Kernel Fusion Matters: Worked Memory-Traffic Example |
| **4.5** | **[Eliminating CPU Overhead: CUDA Graphs & Async Scheduling](part-4-gpu-kernels/4.5-cuda-graphs-and-async-scheduling.md)** | — |
| **4.6** | **[Systematic GPU Profiling: Nsight Systems (nsys) & Nsight Compute (ncu)](part-4-gpu-kernels/4.6-profiling-nsys-and-ncu.md)** | — |

### [Part V · Distributed & Production](part-5-distributed-and-production/README.md) <sub>75 → 100</sub>

| # | Section | Inside |
|---|---|---|
| **5.1** | **[Parallelism Topologies & When to Use Each](part-5-distributed-and-production/5.1-parallelism-topologies.md)** | Megatron Tensor Parallelism: Why Only 2 AllReduces per Layer? |
| **5.2** | **[Mixture-of-Experts (MoE) Inference at Frontier Scale](part-5-distributed-and-production/5.2-moe-at-frontier-scale.md)** | — |
| **5.3** | **[Disaggregated Prefill–Decode (PD) Serving & Heterogeneous GPU Lifecycles](part-5-distributed-and-production/5.3-disaggregated-prefill-decode.md)** | How Disaggregated PD Operates End-to-End |
| **5.4** | **[Specialized Production Serving Patterns](part-5-distributed-and-production/5.4-production-serving-patterns.md)** | — |
| **5.5** | **[Benchmarking, Capacity Planning & Unit Economics](part-5-distributed-and-production/5.5-benchmarking-and-unit-economics.md)** | Designing Realistic Inference Benchmarks |
| **5.6** | **[Production Reliability & Incident Debugging Playbook](part-5-distributed-and-production/5.6-incident-playbook.md)** | — |

### [Part VI · Mastery & Career](part-6-mastery-and-career/README.md) <sub>Mastery & Career</sub>

| # | Section | Inside |
|---|---|---|
| **6.1** | **[The 6-Stage 0-to-100 Self-Study Curriculum](part-6-mastery-and-career/6.1-curriculum.md)** | — |
| **6.2** | **[Twelve Progressive Hands-On Engineering Projects](part-6-mastery-and-career/6.2-twelve-projects.md)** | — |
| **6.3** | **[Frontier-Lab & Chief-Scientist Interview Mastery](part-6-mastery-and-career/6.3-interview-mastery.md)** | A. Five Worked Back-of-the-Envelope Numerical Estimation Drills · B. Six Frontier Systems Design Interview Prompts (With Blueprints) · C. Fifteen Rapid-Fire Technical Interview Questions & Crisp Answers |

---

## 🧰 Quick tools

| Tool | What it is |
|---|---|
| **[🧮 Formulas](formulas.md)** | Every formula on one page, in proper maths notation |
| **[📖 Glossary](glossary.md)** | Every short name (TTFT, GEMM, MLA…) in plain words |
| **[📋 Cheat sheets](cheat-sheets.md)** | All the reference tables: number formats, GPUs, engines, parallelism, incident playbook |
| **[🐍 Calculators](calculators/README.md)** | The formulas as Python functions. Re-runs all 38 worked examples from the handbook |
| **[💻 Code](code)** | The chunked-prefill scheduler and the fused Triton kernel as files |
| **[🛠️ 12 projects](part-6-mastery-and-career/6.2-twelve-projects.md)** | Hands-on builds, each with a "Help me build this" button |
| **[🎯 Interview prep](part-6-mastery-and-career/6.3-interview-mastery.md)** | 5 drills, 6 system-design prompts and 15 quick questions, answers hidden until you click |

---

## 📝 Notes

- Two corrections were made while turning the handbook into this repo: the KV cache bar chart in Figure 3 was redrawn from the KV formula, and one sentence in Drill 2 was fixed. Both are marked where they appear.
- The arithmetic in the worked examples is re-run by [`calculators/inference_math.py`](calculators/inference_math.py). The Triton kernel and the hardware figures (GPU speeds, memory sizes, speedup ranges) were not re-measured for this repo; check vendor pages for current values.
- The buttons open Claude or ChatGPT in your browser. AI can be wrong: use the explanations to understand, and the handbook text as the reference.

## ⚖️ License

Text, figures and animations: CC BY 4.0. Code in `calculators/`, `code/` and `scripts/`: MIT. See [LICENSE](LICENSE).

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
