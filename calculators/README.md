**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# 🐍 Calculators

The handbook's formulas as small Python functions, so you can plug in your own model and GPU. No packages to install.

```bash
python calculators/inference_math.py
```

That command re-runs **all 38 worked examples** from the handbook (the GEMM example, critical batch sizes, the 70B model on 2× H100, the corrected Figure 3, speculative speedup, cost per million tokens and the five interview drills) and prints each result next to the handbook's number.

## Use it for your own numbers

```python
from inference_math import kv_cache_bytes, critical_batch, decode_step_time, spec_speedup, cost_per_million_tokens

GB, TB, TFLOPS = 1e9, 1e12, 1e12

# How big is the KV cache for 32 users with 16K-token chats? (80 layers, 8 KV heads, 128 per head, FP8)
print(kv_cache_bytes(80, 8, 128, 16_384, batch=32, bytes_per_elem=1) / GB, "GB")

# At what batch size does decode stop being limited by memory speed? (FP8 on an H100)
print(critical_batch(1, 1979 * TFLOPS, 3.35 * TB), "tokens")

# How long does one decode step take? (70 GB of weights + the KV cache above, 2x H100)
kv = kv_cache_bytes(80, 8, 128, 16_384, batch=32, bytes_per_elem=1)
print(decode_step_time(70 * GB, kv, 6.70 * TB) * 1e3, "ms")

# Is speculative decoding worth it? (80% acceptance, 5 drafted tokens, draft costs 4% of a target step)
print(spec_speedup(0.80, 5, 0.04, verify_ratio=1.05), "x")

# What does a million output tokens cost? ($48 per hour for the node, 24,000 tokens per second)
print(cost_per_million_tokens(48, 24_000), "dollars")
```

| Function | Formula | Section |
|---|---|---|
| `gemm_flops` | 2 · M · N · K | [0.1](../part-0-foundations/0.1-linear-algebra.md) |
| `arithmetic_intensity`, `ridge_point`, `attainable_perf`, `critical_batch` | Roofline and B\* | [0.5](../part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| `kv_cache_bytes`, `mla_kv_cache_bytes` | KV cache size | [0.5](../part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| `prefill_time`, `decode_step_time` | Prefill and decode time | [1.2](../part-1-inference-physics/1.2-prefill-vs-decode.md) |
| `ring_allreduce_bytes`, `moe_all_to_all_bytes`, `comm_time` | Communication volume | [0.5](../part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| `littles_law`, `mg1_queue_wait` | Queueing | [0.5](../part-0-foundations/0.5-hardware-roofline-and-queueing.md) |
| `paged_waste_fraction` | PagedAttention waste | [2.3](../part-2-serving-engines/2.3-pagedattention-and-vattention.md) |
| `spec_expected_tokens`, `spec_speedup` | Speculative decoding | [3.3](../part-3-quantization-and-speculation/3.3-speculative-decoding.md) |
| `cost_per_million_tokens` | Unit economics | [5.5](../part-5-distributed-and-production/5.5-benchmarking-and-unit-economics.md) |
