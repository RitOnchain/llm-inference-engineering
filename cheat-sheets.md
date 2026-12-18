**[🏠 Home](README.md)** · **[🧮 Formulas](formulas.md)** · **[📖 Glossary](glossary.md)** · **[🧮 Calculators](calculators/README.md)**

# 📋 Cheat sheets

Every reference table from the handbook on one page. Each one links back to the section that explains it.

## IEEE-754 Floating-Point Anatomy: Sign, Exponent, and Mantissa

<sub>From [0.3 Computer Numbers & Floating-Point Arithmetic from Zero](part-0-foundations/0.3-floating-point-and-quantization-math.md)</sub>

| **Format**        | **Bits (S/E/M)** | **Bytes** | **Bias** | **Max Finite Value** | **Primary Inference Role**                                   |
|-------------------|------------------|-----------|----------|----------------------|--------------------------------------------------------------|
| **FP32**          | 32 (1/8/23)      | 4.0       | 127      | ±3.40 × 10^38        | Tensor Core accumulators, RMSNorm/Softmax math               |
| **BF16**          | 16 (1/8/7)       | 2.0       | 127      | ±3.40 × 10^38        | Default full-precision weights & activations (no overflow)   |
| **FP16**          | 16 (1/5/10)      | 2.0       | 15       | ±65,504              | Legacy inference; higher precision than BF16, risks overflow |
| **FP8 E4M3**      | 8 (1/4/3)        | 1.0       | 7        | ±448.0               | Standard Hopper/Blackwell inference weights, activations, KV |
| **FP8 E5M2**      | 8 (1/5/2)        | 1.0       | 15       | ±57,344              | High-dynamic-range activations / gradients                   |
| **INT8**          | 8 (signed)       | 1.0       | N/A      | -128 to +127         | W8A8 / W8A16 integer quantization with per-channel scales    |
| **INT4**          | 4 (packed)       | 0.5       | N/A      | -8 to +7             | W4A16 weight-only quantization (AWQ / GPTQ / Marlin)         |
| **NVFP4 / MXFP4** | 4 (1/2/1)        | 0.5       | 1        | ±6.0 (unscaled)      | Blackwell native FP4 Tensor Cores with block microscaling    |

## Autoregressive Generation Mechanics: Prefill vs. Decode

<sub>From [1.2 Autoregressive Generation Mechanics: Prefill vs. Decode](part-1-inference-physics/1.2-prefill-vs-decode.md)</sub>

| **Property**             | **Phase 1: Prefill (Prompt Processing)**                              | **Phase 2: Decode (Token Generation)**                                                     |
|--------------------------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Input per Step**       | All S prompt tokens in parallel: shape (B, S, d)                      | Exactly 1 new token per sequence: shape (B, 1, d)                                          |
| **Dominant Linear Op**   | Large Matrix-Matrix Multiply (GEMM)                                   | Matrix-Vector / Thin Matrix Multiply (GEMV)                                                |
| **Arithmetic Intensity** | Very High (often \> 1,000 FLOPs/Byte)                                 | Very Low (≈ B FLOPs/Byte at BF16)                                                          |
| **Hardware Bottleneck**  | Compute-Bound (Tensor Core TFLOPS)                                    | Memory-Bandwidth-Bound (HBM TB/s) & Capacity-Bound                                         |
| **Primary User Metric**  | TTFT (Time to First Token)                                            | TPOT / ITL (Time Per Output Token / Inter-Token Latency)                                   |
| **KV Cache Behavior**    | Writes S new K/V vectors per layer to HBM                             | Reads ALL prior S+t K/V vectors & appends 1 new K/V                                        |
| **Optimization Levers**  | FlashAttention, FP8/FP4 Tensor Cores, Prefix Caching, Chunked Prefill | Quantization (W4/FP8/FP4), Continuous Batching, Speculative Decoding, CUDA Graphs, MLA/GQA |

## GPU Hardware Architecture for Inference: Hopper vs. Blackwell

<sub>From [1.4 GPU Hardware Architecture for Inference: Hopper vs. Blackwell](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md)</sub>

| **Memory / Compute Tier**     | **Typical Capacity (per GPU)**          | **Bandwidth / Latency**            | **Role in LLM Inference**                               |
|-------------------------------|-----------------------------------------|------------------------------------|---------------------------------------------------------|
| **Registers (per SM)**        | 256 KB / SM (~33 MB total)              | ~100+ TB/s \| 1 cycle              | Thread-local accumulators, Tensor Core fragments        |
| **SRAM / Shared Memory + L1** | 228 KB / SM (~30 MB total)              | ~30–50 TB/s \| ~20–30 cyc          | FlashAttention Q/K/V tiles, GEMM staging tiles          |
| **L2 Cache (Chip-Wide)**      | 50 MB (H100) – 126 MB (B200)            | ~12+ TB/s \| ~200 cyc              | Hot weight reuse, small lookup tables, cross-SM sharing |
| **HBM3 / HBM3e (VRAM)**       | 80 GB (H100) – 192 GB (B200)            | 3.35 – 8.0 TB/s \| ~400 cyc        | Model weights, paged KV cache, activations              |
| **NVLink / NVSwitch (Intra)** | 8 GPUs (Hopper) / 72 GPUs (GB200 NVL72) | 900 – 1,800 GB/s bidir             | Tensor Parallelism AllReduce, Wide-EP All-to-All        |
| **PCIe Gen5 / Host DRAM**     | 1–4 TB CPU RAM per node                 | 64–128 GB/s per GPU                | Tier-2 KV cache offloading, weight loading              |
| **InfiniBand / RoCE RDMA**    | Cluster-wide fabric                     | 50–100 GB/s per NIC (400–800 Gb/s) | Inter-node PP, Wide-EP, Disaggregated P→D KV transfer   |

## Architectural Shifts from Hopper (H100/H200) to Blackwell (B200/GB200/GB300)

<sub>From [1.4 GPU Hardware Architecture for Inference: Hopper vs. Blackwell](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md)</sub>

| **Specification (Per GPU)** | **H100 SXM**            | **H200 SXM**                   | **B200 SXM / GB200**          | **GB300 (Blackwell Ultra)**             |
|-----------------------------|-------------------------|--------------------------------|-------------------------------|-----------------------------------------|
| **HBM Capacity**            | 80 GB HBM3              | 141 GB HBM3e                   | 180–192 GB HBM3e              | 288 GB HBM3e                            |
| **HBM Bandwidth**           | 3.35 TB/s               | 4.80 TB/s                      | 8.00 TB/s                     | 8.00 TB/s                               |
| **BF16 Dense Tensor**       | 989 TFLOPS              | 989 TFLOPS                     | 2,250 TFLOPS                  | 2,250+ TFLOPS                           |
| **FP8 Dense Tensor**        | 1,979 TFLOPS            | 1,979 TFLOPS                   | 4,500 TFLOPS                  | 4,500+ TFLOPS                           |
| **FP4 Dense Tensor**        | Emulated only           | Emulated only                  | 9,000 TFLOPS (NVFP4)          | 15,000 TFLOPS (NVFP4)                   |
| **NVLink Bandwidth**        | 900 GB/s (8-GPU)        | 900 GB/s (8-GPU)               | 1,800 GB/s (up to 72-GPU)     | 1,800 GB/s (72-GPU NVL72)               |
| **Key Inference Impact**    | FP8 baseline, TMA/WGMMA | 1.43× decode BW & 1.76× KV cap | Native NVFP4 + 72-GPU Wide-EP | Massive KV concurrency & 260M+ tok/s/MW |

## Architectural Comparison of Modern Serving Engines

<sub>From [2.6 Architectural Comparison of Modern Serving Engines](part-2-serving-engines/2.6-serving-engines-compared.md)</sub>

| **Engine**        | **Core Execution Philosophy**                                           | **Signature Strengths**                                                                                                   | **Ideal Production Use Cases**                                                                        |
|-------------------|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| **vLLM**          | Runtime flexibility, HF-native weight loading, modular V1 engine        | PagedAttention, chunked prefill, piecewise CUDA graphs, broadest model & quantization ecosystem, huge community           | General-purpose cloud serving, rapid model onboarding, multi-LoRA, heterogeneous GPU fleets           |
| **SGLang**        | Co-designed runtime + frontend DSL, zero-overhead CPU scheduler         | RadixAttention prefix trees, top-tier MoE Wide-EP & PD disaggregation, EAGLE-3/MTP spec-dec, agentic/structured workloads | High-prefix-reuse agents, frontier MoE models, maximum throughput & low-latency structured generation |
| **TensorRT-LLM**  | Ahead-of-time (AOT) compiled C++/CUDA TensorRT engines                  | Bare-metal NVIDIA kernel fusion, day-0 Blackwell NVFP4/FP8 peak efficiency, tightest \$/token on NVIDIA                   | Locked-in flagship models on NVIDIA Hopper/Blackwell where every 5% \$/token gain matters             |
| **llama.cpp**     | Pure C/C++ zero-dependency portable runtime (GGUF format)               | Runs everywhere (CPU, Apple Metal, CUDA, Vulkan), fine-grained K-quant mixed bit-widths (Q4_K_M, Q8_0)                    | Local desktop/laptop inference, edge devices, hybrid CPU+GPU offloading                               |
| **MLX / MLC-LLM** | Unified-memory array framework (Apple) / TVM-compiled universal kernels | Zero-copy Apple Silicon unified memory (MLX); mobile/WebGPU/NPU compilation (MLC)                                         | Mac Studio/MacBook local clusters, iOS/Android on-device & browser inference                          |

## Evolution of Drafting Architectures (2024 → 2026 Frontier)

<sub>From [3.3 Speculative Decoding: From First Principles to 2026 Frontier](part-3-quantization-and-speculation/3.3-speculative-decoding.md)</sub>

| **Method**                                                             | **How It Drafts**                                                                                                           | **Typical Acceptance / Speedup** | **Operational Tradeoffs**                                                                                    |
|------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Independent Draft Model**                                            | Separate smaller LLM (e.g., 1B–3B drafting for 70B) with identical tokenizer                                                | 1.8× – 2.5×                      | Dual-model tax: separate KV cache, extra VRAM, distribution mismatch on specialized domains                  |
| **N-Gram / Prompt Lookup**                                             | Matches recent n-grams directly from prompt/context (zero model compute!)                                                   | 2× – 5× on RAG/editing/code      | Free (0 extra VRAM/FLOPs), huge win for summarization & code edits; weak on creative text                    |
| **Medusa**                                                             | Multiple parallel linear MLP heads on final hidden state predicting t+1, t+2, ...                                           | 1.8× – 2.3×                      | Simple single-model design, but heads predict independently without seeing prior drafted tokens              |
| **EAGLE / EAGLE-2**                                                    | Lightweight 1-layer autoregressive Transformer drafting directly in FEATURE (hidden-state) space + dynamic confidence trees | 2.8× – 4.0×                      | Far higher acceptance than raw-token drafting; \<2% parameter overhead; eliminates dual-model tax            |
| **EAGLE-3**                                                            | Multi-layer feature fusion (fusing low, mid, and high target layers) + Training-Time Test (TTT) multi-step rollout training | 3.5× – 5.5×                      | State-of-the-art acceptance across chat, code, and reasoning; natively integrated in SGLang, vLLM, llama.cpp |
| **Native Multi-Token Prediction (MTP)**                                | Target model pre-trained natively with sequential MTP prediction heads (e.g., DeepSeek-style)                               | 2.5× – 4.0×                      | Zero external draft training required; weights ship inside the base checkpoint itself                        |
| **Semi-Autoregressive & Hidden-State Mixing (DSpark / Async SpecDec)** | Predicts blocks of tokens in parallel with confidence-based adaptive scheduling & overlapped draft/verify                   | 3.5× – 6.0×                      | Eliminates sequential draft-loop bottleneck when K is large                                                  |

## The Core Algorithm: SRAM Tiling + Online Safe Softmax

<sub>From [4.2 FlashAttention Evolution (FA1 → FA2 → FA3 → FA4)](part-4-gpu-kernels/4.2-flashattention.md)</sub>

| **Generation**       | **Target Hardware**    | **Core Algorithmic & Hardware Breakthroughs**                                                                                                                                                                                        | **Peak Utilization**                    |
|----------------------|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **FlashAttention-1** | Ampere (A100)          | SRAM tiling + online softmax + backward recomputation; eliminated O(S^2) HBM traffic                                                                                                                                                 | ~35–45% Peak TFLOPS                     |
| **FlashAttention-2** | Ampere / Hopper        | Swapped Q/K loop order (fewer shared-mem syncs), parallelized across sequence length, partitioned warps over Q instead of K to avoid inter-warp reductions                                                                           | ~65–73% on A100 (~35% on H100)          |
| **FlashAttention-3** | Hopper (H100/H200)     | Asynchronous TMA (Tensor Memory Accelerator) loads, WGMMA warp-group Tensor Core instructions, Warp Specialization (producer warps load HBM while consumer warps compute GEMM + softmax simultaneously), incoherent FP8 quantization | ~75–85% on H100 (~740–1,200 TFLOPS FP8) |
| **FlashAttention-4** | Blackwell (B200/GB200) | 5th-gen Tensor Cores (UMMA / tcgen05), Tensor Memory (TMEM) accumulator offload freeing register pressure, software-emulated polynomial exp2() to overcome SFU (Special Function Unit) exponential bottlenecks                       | ~80%+ on Blackwell                      |

## Triton vs. CUTLASS/CuTe vs. Raw CUDA/PTX & Kernel Fusion

<sub>From [4.4 Triton vs. CUTLASS/CuTe vs. Raw CUDA/PTX & Kernel Fusion](part-4-gpu-kernels/4.4-triton-cutlass-and-kernel-fusion.md)</sub>

| **Layer**                          | **Development Speed**      | **Peak Performance**     | **When to Use**                                                                                        |
|------------------------------------|----------------------------|--------------------------|--------------------------------------------------------------------------------------------------------|
| **torch.compile (Inductor)**       | Minutes (1-line decorator) | 80–92% of hand-tuned     | Elementwise chains, activation fusions, rapid prototyping                                              |
| **Triton (Python Block DSL)**      | Hours to Days              | 85–97% of hand-tuned     | Fused RMSNorm+Residual+Quant, RoPE, custom softmax, MoE routing, paged KV copy                         |
| **CUTLASS / CuTe (C++ Templates)** | Days to Weeks              | 97–100% of hardware peak | Custom FP8/NVFP4 GEMMs, grouped MoE GEMMs, FlashAttention-3/4, persistent warp-specialized kernels     |
| **Raw CUDA C++ / Inline PTX**      | Weeks                      | 100% (hardware ceiling)  | Ultra-low-level bit-packing (Marlin INT4), custom RDMA/NVLink All-to-All (DeepEP), hardware intrinsics |

## Parallelism Topologies & When to Use Each

<sub>From [5.1 Parallelism Topologies & When to Use Each](part-5-distributed-and-production/5.1-parallelism-topologies.md)</sub>

| **Strategy**                                 | **What Is Sharded**                                     | **Communication Pattern**                                         | **Best For & Hardware Scope**                                                                                         |
|----------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| **Data Parallelism (DP)**                    | Requests / batches (full weights replicated)            | Zero inter-GPU sync during forward pass                           | Highest throughput/GPU when model fits on 1 GPU (or 1 TP group)                                                       |
| **Tensor Parallelism (TP)**                  | Weight matrices split column/row-wise inside each layer | 2× AllReduce per layer (latency-critical, synchronous)            | Lowering single-request TTFT & TPOT; strictly intra-node over NVLink (TP=2, 4, 8)                                     |
| **Pipeline Parallelism (PP)**                | Whole layers partitioned sequentially across nodes      | Point-to-point Send/Recv of activations at stage boundaries       | Scaling huge dense models across nodes over slower InfiniBand/Ethernet; raises throughput, NOT single-request latency |
| **Context / Sequence Parallelism (CP / SP)** | Prompt sequence length S split across GPUs              | Ring Attention (async KV ring) or Ulysses All-to-All across heads | Ultra-long context prefills (128K–1M+ tokens) that exceed 1 GPU's activation/KV HBM                                   |
| **Expert Parallelism (EP / Wide EP)**        | MoE routed experts placed on different GPUs             | 2× All-to-All (Token Dispatch + Combine) per MoE layer            | Large sparse MoE models (e.g., 64–256 experts); combined with DP-Attention for massive decode throughput              |

## Production Reliability & Incident Debugging Playbook

<sub>From [5.6 Production Reliability & Incident Debugging Playbook](part-5-distributed-and-production/5.6-incident-playbook.md)</sub>

| **Production Symptom**                                     | **Most Likely Root Causes**                                                                                                          | **Immediate Triage & Permanent Fix**                                                                                                                        |
|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sudden P99 ITL Spikes (500 ms – 2 s freezes)**           | Unchunked long prefill stalling decode; Python GC/tokenization on main loop; KV preemption/recompute storm                           | Enable chunked prefill (cap max_num_batched_tokens=2048–4096); move tokenizer to separate process; lower max concurrency or enable PD disaggregation        |
| **CUDA Out-of-Memory (OOM) Under Traffic Burst**           | KV memory fraction too aggressive (\>0.95) leaving no headroom for CUDA Graph/activation workspace; long-context activation spike    | Lower gpu_memory_utilization to 0.88–0.90; cap max_num_batched_tokens; enable FP8 KV cache; audit PyTorch allocator fragmentation                           |
| **KV Cache Thrashing (Throughput Collapses to Near Zero)** | Too many long-context requests admitted simultaneously → continuous preemption & recomputation loop                                  | Tighten admission control / max_num_seqs; switch preemption mode or add host DRAM KV offloading; autoscale on KV utilization \>75%                          |
| **Prefix Cache Hit Rate Drops from 85% to \<5%**           | Round-robin load balancer scattering multi-turn sessions across replicas; dynamic timestamp/UUID injected at start of system prompt! | Move dynamic timestamps to the END of prompt; enable prefix-sticky KV-aware routing; deploy shared cluster-wide KV pool                                     |
| **Silent Accuracy / JSON-Format Degradation**              | Quantization outlier blowup in FP8/INT4; bad calibration set; uncalibrated FP8 KV cache on long context; temperature/mask bug        | Compare per-token KL divergence vs. BF16; keep router/LM-head/embeddings in BF16; run needle-in-a-haystack & structured-output evals                        |
| **NCCL Hang / Collective Timeout (TP or Wide-EP)**         | One GPU straggler / ECC memory error / IB link flap; mismatched batch shapes across DP/EP ranks causing asymmetric collective entry  | Inspect dmesg/Xid errors & IB counters; enable NCCL_DEBUG=INFO & TORCH_NCCL_ASYNC_ERROR_HANDLING=1; ensure padded dummy steps keep DP/EP ranks synchronized |
| **CUDA Illegal Memory Access (IMA)**                       | Out-of-bounds block-table index in custom paged/Triton kernel; sequence length exceeding max_position_embeddings / RoPE table        | Reproduce with CUDA_LAUNCH_BLOCKING=1 and compute-sanitizer --tool memcheck; validate block-table bounds & RoPE max_seq_len at ingress                      |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
