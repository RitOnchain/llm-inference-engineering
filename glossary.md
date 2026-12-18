**[🏠 Home](README.md)** · **[🧮 Formulas](formulas.md)** · **[📋 Cheat sheets](cheat-sheets.md)**

# 📖 Glossary

Every short name and term the handbook uses, in plain words, with the section where it is explained properly.

## Metrics

| Term | Plain meaning | Section |
|---|---|---|
| **TTFT** | Time To First Token. How long you wait before the first word appears. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **TPOT** | Time Per Output Token. The average time between words while the answer streams. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **ITL** | Inter-Token Latency. The gap between each pair of streamed tokens, one by one. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **E2E** | End-to-end latency. Total time from sending the request to the last token. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **Throughput** | Total tokens per second across all users. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **Goodput** | Throughput that still meets the latency targets. The number that matters for cost. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **SLO** | Service Level Objective. A latency target, such as "P99 TTFT under 500 ms". | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **P95 / P99** | The latency that 95% or 99% of requests are faster than. | [1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md) |
| **MFU** | Model FLOPs Utilization. The share of the GPU's peak compute a model really uses. | [1.2](part-1-inference-physics/1.2-prefill-vs-decode.md) |
| **MBU** | Memory Bandwidth Utilization. The share of the GPU's peak memory speed really used. | [1.2](part-1-inference-physics/1.2-prefill-vs-decode.md) |
| **PPL** | Perplexity. How "surprised" a model is by text. Lower is better. | [0.2](part-0-foundations/0.2-probability-and-sampling.md) |
| **KL divergence** | A distance between two probability distributions. Used to check a quantized model against the original. | [0.2](part-0-foundations/0.2-probability-and-sampling.md) |
| **SQNR** | Signal-to-Quantization-Noise Ratio. How much error quantization added, in decibels. | [0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md) |

## Maths and model

| Term | Plain meaning | Section |
|---|---|---|
| **FLOP** | One floating-point operation (a multiply or an add). | [0.1](part-0-foundations/0.1-linear-algebra.md) |
| **GEMV** | Matrix times vector. What decode does for one token. | [0.1](part-0-foundations/0.1-linear-algebra.md) |
| **GEMM** | Matrix times matrix. What prefill and big batches do. | [0.1](part-0-foundations/0.1-linear-algebra.md) |
| **2MNK** | The FLOP count of a matrix multiply. | [0.1](part-0-foundations/0.1-linear-algebra.md) |
| **Logits** | The raw scores a model gives every token before they become probabilities. | [0.2](part-0-foundations/0.2-probability-and-sampling.md) |
| **Softmax** | Turns logits into probabilities that add up to 1. | [0.2](part-0-foundations/0.2-probability-and-sampling.md) |
| **Temperature, Top-K, Top-P, Min-P** | Ways to choose the next token from the probabilities. | [0.2](part-0-foundations/0.2-probability-and-sampling.md) |
| **BPE** | Byte-Pair Encoding. How text is split into tokens. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **RMSNorm / LayerNorm** | Steps that keep numbers in a stable range between layers. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **RoPE** | Rotary Position Embeddings. Tells attention where each token sits by rotating vectors. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **MHA / GQA / MQA** | Multi-Head, Grouped-Query and Multi-Query Attention. They differ in how many key/value heads are stored. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **MLA** | Multi-Head Latent Attention. Stores a small compressed vector instead of full keys and values. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **FFN / SwiGLU** | The feed-forward block after attention, and the gated version modern models use. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **MoE** | Mixture of Experts. Many feed-forward "experts"; each token uses only a few. | [0.4](part-0-foundations/0.4-transformer-math.md) |
| **SSM** | State-Space Model (Mamba-style) layer. An alternative to full attention. | [1.6](part-1-inference-physics/1.6-kv-cache.md) |
| **LoRA** | Low-Rank Adaptation. A small add-on that fine-tunes a base model. | [5.4](part-5-distributed-and-production/5.4-production-serving-patterns.md) |
| **CoT** | Chain of Thought. Long reasoning output before the final answer. | [5.4](part-5-distributed-and-production/5.4-production-serving-patterns.md) |
| **ViT** | Vision Transformer. The image encoder in multimodal models. | [5.4](part-5-distributed-and-production/5.4-production-serving-patterns.md) |

## Numbers and quantization

| Term | Plain meaning | Section |
|---|---|---|
| **FP32 / BF16 / FP16 / FP8 / FP4** | Floating-point formats using 32, 16, 16, 8 and 4 bits per number. | [0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md) |
| **E4M3 / E5M2 / E2M1** | How a small float splits its bits between exponent (E) and mantissa (M). | [0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md) |
| **INT8 / INT4** | Whole-number formats using 8 or 4 bits. | [0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md) |
| **NVFP4 / MXFP4** | 4-bit float formats where small blocks of numbers share a scale. | [0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md) |
| **Quantization** | Storing numbers with fewer bits to move fewer bytes. | [3.1](part-3-quantization-and-speculation/3.1-production-quantization.md) |
| **W4A16, W8A8, W4A4** | Bits used for Weights and Activations. W4A16 means 4-bit weights, 16-bit activations. | [3.1](part-3-quantization-and-speculation/3.1-production-quantization.md) |
| **PTQ** | Post-Training Quantization. Quantizing a model after it is trained. | [3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md) |
| **RTN** | Round To Nearest. The simplest quantization. | [3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md) |
| **GPTQ, AWQ, SmoothQuant, SpinQuant, QuaRot** | Smarter quantization methods that handle outlier values. | [3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md) |
| **Marlin** | A fast kernel style for running 4-bit weights. | [3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md) |
| **Calibration** | Running sample text through a model to choose good quantization scales. | [3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md) |

## Serving

| Term | Plain meaning | Section |
|---|---|---|
| **Prefill** | Reading the whole prompt in one parallel pass. | [1.2](part-1-inference-physics/1.2-prefill-vs-decode.md) |
| **Decode** | Writing the answer one token at a time. | [1.2](part-1-inference-physics/1.2-prefill-vs-decode.md) |
| **KV cache** | Saved keys and values from earlier tokens, so they are not recomputed. | [1.6](part-1-inference-physics/1.6-kv-cache.md) |
| **Continuous batching** | Letting requests join and leave the batch after every token. | [2.2](part-2-serving-engines/2.2-batching-and-chunked-prefill.md) |
| **Chunked prefill** | Cutting a long prompt into pieces so it does not freeze other users. | [2.2](part-2-serving-engines/2.2-batching-and-chunked-prefill.md) |
| **PagedAttention** | Storing the KV cache in small fixed blocks, like an operating system's memory pages. | [2.3](part-2-serving-engines/2.3-pagedattention-and-vattention.md) |
| **CoW** | Copy-on-Write. Sharing a block until someone changes it. | [2.3](part-2-serving-engines/2.3-pagedattention-and-vattention.md) |
| **Prefix caching** | Reusing the KV cache when prompts start the same way. | [2.4](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md) |
| **RadixAttention** | Prefix caching organised as a tree of shared prompt pieces. | [2.4](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md) |
| **LRU** | Least Recently Used. A rule for what to evict first. | [2.4](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md) |
| **Constrained decoding** | Forcing output to follow a format such as JSON. | [2.5](part-2-serving-engines/2.5-constrained-decoding.md) |
| **CFG / FSM / PDA** | Context-Free Grammar, Finite-State Machine, Pushdown Automaton. Tools that describe valid output. | [2.5](part-2-serving-engines/2.5-constrained-decoding.md) |
| **SSE** | Server-Sent Events. How tokens stream to the client. | [2.1](part-2-serving-engines/2.1-request-lifecycle.md) |
| **EOS** | End Of Sequence. The token that says the answer is finished. | [2.1](part-2-serving-engines/2.1-request-lifecycle.md) |
| **Speculative decoding** | A small fast model guesses several tokens; the big model checks them all at once. | [3.3](part-3-quantization-and-speculation/3.3-speculative-decoding.md) |
| **EAGLE, Medusa, MTP** | Ways to produce the guesses for speculative decoding. | [3.3](part-3-quantization-and-speculation/3.3-speculative-decoding.md) |
| **RAG** | Retrieval-Augmented Generation. Adding looked-up documents to the prompt. | [2.4](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md) |

## GPU and kernels

| Term | Plain meaning | Section |
|---|---|---|
| **HBM** | High Bandwidth Memory. The GPU's main memory (VRAM). | [1.4](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md) |
| **SRAM / shared memory** | Small, very fast memory inside the GPU chip. | [1.4](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md) |
| **Tensor Cores** | The GPU units built for fast matrix maths. | [1.4](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md) |
| **TFLOPS** | Trillions of FLOPs per second. | [1.4](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md) |
| **NVLink / InfiniBand / RDMA** | Fast links between GPUs and between machines. | [1.4](part-1-inference-physics/1.4-gpu-hardware-hopper-vs-blackwell.md) |
| **Arithmetic intensity** | FLOPs done per byte moved from memory. | [0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| **Roofline / ridge point** | A chart showing whether work is limited by compute or by memory speed, and the point where it switches. | [0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| **B\*** | Critical batch size. Where decode stops being limited by memory speed. | [0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| **SM** | Streaming Multiprocessor. One of the GPU's many compute units. | [4.1](part-4-gpu-kernels/4.1-cuda-execution-model.md) |
| **Warp** | A group of 32 GPU threads that run the same instruction together. | [4.1](part-4-gpu-kernels/4.1-cuda-execution-model.md) |
| **CTA** | Cooperative Thread Array. A thread block. | [4.1](part-4-gpu-kernels/4.1-cuda-execution-model.md) |
| **Coalescing** | Combining many small memory reads into one. | [4.1](part-4-gpu-kernels/4.1-cuda-execution-model.md) |
| **Occupancy** | How many warps are active on an SM compared with the maximum. | [4.1](part-4-gpu-kernels/4.1-cuda-execution-model.md) |
| **FlashAttention** | Exact attention computed in small tiles that fit in fast memory. | [4.2](part-4-gpu-kernels/4.2-flashattention.md) |
| **TMA / WGMMA / TMEM** | Hardware features newer FlashAttention versions use. | [4.2](part-4-gpu-kernels/4.2-flashattention.md) |
| **FlashDecoding / Split-K** | Splitting a long KV sequence across the whole GPU during decode. | [4.3](part-4-gpu-kernels/4.3-decode-attention-kernels.md) |
| **LSE** | Log-Sum-Exp. The number used to merge partial attention results exactly. | [4.3](part-4-gpu-kernels/4.3-decode-attention-kernels.md) |
| **Triton, CUTLASS, CuTe, PTX** | Tools and languages for writing GPU kernels, from easier to lowest level. | [4.4](part-4-gpu-kernels/4.4-triton-cutlass-and-kernel-fusion.md) |
| **Kernel fusion** | Doing several steps in one GPU kernel to cut memory traffic. | [4.4](part-4-gpu-kernels/4.4-triton-cutlass-and-kernel-fusion.md) |
| **CUDA Graph** | A recorded sequence of GPU kernels replayed with one call. | [4.5](part-4-gpu-kernels/4.5-cuda-graphs-and-async-scheduling.md) |
| **nsys / ncu** | NVIDIA's timeline profiler and single-kernel profiler. | [4.6](part-4-gpu-kernels/4.6-profiling-nsys-and-ncu.md) |

## Distributed and production

| Term | Plain meaning | Section |
|---|---|---|
| **DP / TP / PP / CP / EP** | Data, Tensor, Pipeline, Context and Expert Parallelism. Ways to split work across GPUs. | [5.1](part-5-distributed-and-production/5.1-parallelism-topologies.md) |
| **All-reduce / All-to-all** | Group messages between GPUs: sum everyone's data, or send different data to each GPU. | [0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| **NCCL** | NVIDIA's library for those group messages. | [5.6](part-5-distributed-and-production/5.6-incident-playbook.md) |
| **Wide EP** | Spreading a MoE model's experts across many GPUs. | [5.2](part-5-distributed-and-production/5.2-moe-at-frontier-scale.md) |
| **TBO** | Two-Batch Overlap. Hiding network time behind useful maths. | [5.2](part-5-distributed-and-production/5.2-moe-at-frontier-scale.md) |
| **EPLB** | Expert Parallel Load Balancing. Adding copies of busy experts. | [5.2](part-5-distributed-and-production/5.2-moe-at-frontier-scale.md) |
| **PD disaggregation** | Running prefill and decode on separate groups of GPUs. | [5.3](part-5-distributed-and-production/5.3-disaggregated-prefill-decode.md) |
| **KV-aware routing** | Sending a request to the machine that already holds its cache. | [5.3](part-5-distributed-and-production/5.3-disaggregated-prefill-decode.md) |
| **SGMV** | Segmented Gather Matrix-Vector. A kernel that batches different LoRA adapters together. | [5.4](part-5-distributed-and-production/5.4-production-serving-patterns.md) |
| **Open-loop load test** | Sending requests at a fixed rate, whatever the server does. | [5.5](part-5-distributed-and-production/5.5-benchmarking-and-unit-economics.md) |
| **Little's Law** | Average requests in the system = arrival rate × time each one spends. | [0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| **OOM** | Out Of Memory. | [5.6](part-5-distributed-and-production/5.6-incident-playbook.md) |
| **IMA** | Illegal Memory Access. A kernel touched memory it should not. | [5.6](part-5-distributed-and-production/5.6-incident-playbook.md) |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md)</sub>

</div>
