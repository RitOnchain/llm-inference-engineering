"""The handbook's formulas as small Python functions. No dependencies.

    python calculators/inference_math.py          # re-runs every worked example in the handbook

Units: bytes, FLOPs, seconds unless a name says otherwise. GB = 1e9 bytes, TB/s = 1e12 bytes/s.
"""
import math

GB, TB, TFLOPS = 1e9, 1e12, 1e12


# ---- Part 0.1: linear algebra -------------------------------------------------
def gemm_flops(m, n, k):
    """FLOPs to multiply an (M, K) matrix by a (K, N) matrix: 2 * M * N * K."""
    return 2 * m * n * k


def arithmetic_intensity(flops, bytes_moved):
    """FLOPs per byte moved from GPU memory."""
    return flops / bytes_moved


# ---- Part 0.5 / 1.5: roofline --------------------------------------------------
def ridge_point(peak_flops, peak_bw):
    """I* = peak compute / peak memory bandwidth, in FLOPs per byte."""
    return peak_flops / peak_bw


def attainable_perf(intensity, peak_flops, peak_bw):
    """Perf(I) = min(peak compute, I * peak bandwidth)."""
    return min(peak_flops, intensity * peak_bw)


def critical_batch(bytes_per_param, peak_flops, peak_bw):
    """B* = (b / 2) * I*: the batch size where decode stops being bandwidth-bound."""
    return (bytes_per_param / 2) * ridge_point(peak_flops, peak_bw)


# ---- Part 0.5 / 1.6: KV cache --------------------------------------------------
def kv_cache_bytes(layers, n_kv, d_head, seq_len, batch=1, bytes_per_elem=2):
    """KV_Bytes = 2 * L * n_kv * d_head * S * B * bytes_per_elem."""
    return 2 * layers * n_kv * d_head * seq_len * batch * bytes_per_elem


def mla_kv_cache_bytes(layers, latent_plus_rope, seq_len, batch=1, bytes_per_elem=2):
    """MLA: replace 2 * n_kv * d_head with (d_c + d_rope)."""
    return layers * latent_plus_rope * seq_len * batch * bytes_per_elem


# ---- Part 1.2: prefill and decode time -----------------------------------------
def prefill_time(params, seq_len, layers, d_model, peak_flops, mfu=0.6):
    """T_prefill >= (2*P*S + 2*L*S^2*d) / (MFU * peak FLOPs)."""
    return (2 * params * seq_len + 2 * layers * seq_len ** 2 * d_model) / (mfu * peak_flops)


def decode_step_time(weight_bytes, kv_bytes_read, peak_bw, mbu=0.8):
    """T_decode_step >= (weight bytes + KV bytes read) / (MBU * peak bandwidth)."""
    return (weight_bytes + kv_bytes_read) / (mbu * peak_bw)


# ---- Part 0.5: communication and queueing ---------------------------------------
def ring_allreduce_bytes(message_bytes, ranks):
    """Per-GPU bytes for a ring all-reduce: 2 * ((N - 1) / N) * M."""
    return 2 * ((ranks - 1) / ranks) * message_bytes


def moe_all_to_all_bytes(tokens, top_k, d_model, ranks, bytes_per_elem=2):
    """Per-GPU bytes sent in one MoE dispatch: ((N - 1) / N) * T * K * d_model * bytes."""
    return ((ranks - 1) / ranks) * tokens * top_k * d_model * bytes_per_elem


def comm_time(bytes_per_gpu, link_bw, latency=0.0):
    """T_comm = latency + bytes / one-way link bandwidth."""
    return latency + bytes_per_gpu / link_bw


def littles_law(arrival_rate, time_in_system):
    """L = lambda * W: average number of requests in the system."""
    return arrival_rate * time_in_system


def mg1_queue_wait(utilization, service_cv, mean_service):
    """Pollaczek-Khinchine: W_q = (rho / (1 - rho)) * ((1 + Cv^2) / 2) * E[S]."""
    return (utilization / (1 - utilization)) * ((1 + service_cv ** 2) / 2) * mean_service


# ---- Part 2.3: paged KV memory --------------------------------------------------
def paged_waste_fraction(block_tokens, avg_seq_tokens):
    """Average internal waste of PagedAttention: (B_block / 2) / average sequence length."""
    return (block_tokens / 2) / avg_seq_tokens


# ---- Part 3.3: speculative decoding ----------------------------------------------
def spec_expected_tokens(alpha, k):
    """E[tokens] = (1 - alpha^(K+1)) / (1 - alpha)."""
    return (1 - alpha ** (k + 1)) / (1 - alpha)


def spec_speedup(alpha, k, draft_cost, verify_ratio=1.0):
    """Speedup = E[tokens] / (K * c + T_verify_ratio)."""
    return spec_expected_tokens(alpha, k) / (k * draft_cost + verify_ratio)


# ---- Part 5.5: unit economics ------------------------------------------------------
def cost_per_million_tokens(hourly_cost_total, goodput_tok_per_s):
    """$ per 1M output tokens = (hourly cost / 3600) / (goodput / 1e6)."""
    return (hourly_cost_total / 3600) / (goodput_tok_per_s / 1e6)


# ---- Every worked example in the handbook, re-run -----------------------------------
def _check(name, got, want, tol=0.01):
    ok = abs(got - want) <= tol * abs(want)
    print(f"  {'OK ' if ok else 'BAD'} {name}: {got:,.4g} (handbook: {want:,.4g})")
    return ok


def run_examples():
    r = []
    print("0.1 GEMM vs GEMV (K = N = 8192, BF16, H100)")
    w = 8192 * 8192 * 2
    r.append(_check("weight bytes (MB)", w / 1e6, 134.2))
    r.append(_check("decode M=1 intensity", arithmetic_intensity(gemm_flops(1, 8192, 8192), w), 1.0))
    r.append(_check("read time (microseconds)", w / (3350 * GB) * 1e6, 40.1))
    b512 = 2 * (512 * 8192 + 8192 * 8192 + 512 * 8192)
    r.append(_check("M=512 FLOPs (GFLOPs)", gemm_flops(512, 8192, 8192) / 1e9, 68.72))
    r.append(_check("M=512 intensity", arithmetic_intensity(gemm_flops(512, 8192, 8192), b512), 455.1))

    print("0.5 Critical batch size B*")
    r.append(_check("H100 BF16", critical_batch(2, 989 * TFLOPS, 3.35 * TB), 295))
    r.append(_check("H100 FP8", critical_batch(1, 1979 * TFLOPS, 3.35 * TB), 295))
    r.append(_check("B200 FP8", critical_batch(1, 4500 * TFLOPS, 8.0 * TB), 281))
    r.append(_check("B200 FP4", critical_batch(0.5, 9000 * TFLOPS, 8.0 * TB), 281))

    print("1.2 70B dense model on 2x H100, FP8 weights and FP8 KV")
    r.append(_check("prefill 8,192 tokens (s)", prefill_time(70e9, 8192, 80, 8192, 3958 * TFLOPS, 0.6), 0.52))
    kv1 = kv_cache_bytes(80, 8, 128, 8192, 1, 1)
    r.append(_check("KV bytes, batch 1 (GB)", kv1 / GB, 1.34))
    t1 = decode_step_time(70 * GB, kv1, 6.70 * TB, 0.8)
    r.append(_check("decode step, batch 1 (ms)", t1 * 1e3, 13.3))
    t64 = decode_step_time(70 * GB, 64 * kv1, 6.70 * TB, 0.8)
    r.append(_check("decode step, batch 64 (ms)", t64 * 1e3, 29.1))
    r.append(_check("aggregate tok/s, batch 64", 64 / t64, 2200))

    print("1.6 Figure 3 (corrected): KV cache for one 128,000-token request, 80 layers")
    r.append(_check("MHA 64 heads, BF16 (GB)", kv_cache_bytes(80, 64, 128, 128_000) / GB, 335.5))
    r.append(_check("GQA-8, BF16 (GB)", kv_cache_bytes(80, 8, 128, 128_000) / GB, 41.9))
    r.append(_check("GQA-8, FP8 (GB)", kv_cache_bytes(80, 8, 128, 128_000, 1, 1) / GB, 21.0))
    r.append(_check("MQA, BF16 (GB)", kv_cache_bytes(80, 1, 128, 128_000) / GB, 5.24))
    r.append(_check("MLA 576 values, BF16 (GB)", mla_kv_cache_bytes(80, 576, 128_000) / GB, 11.8))

    print("2.3 PagedAttention waste, 2.4 KV tiers, 5.3 KV handoff")
    r.append(_check("waste, 16-token blocks, 512-token average (%)", paged_waste_fraction(16, 512) * 100, 1.56))
    r.append(_check("16K-token FP8 KV (GB)", kv_cache_bytes(80, 8, 128, 16_384, 1, 1) / GB, 2.6, 0.04))
    kv4k = kv_cache_bytes(80, 8, 128, 4096, 1, 1)
    r.append(_check("4K-token FP8 KV (GB)", kv4k / GB, 0.67))
    r.append(_check("handoff over 50 GB/s (ms)", comm_time(kv4k, 50 * GB) * 1e3, 13, 0.05))

    print("3.3 Speculative decoding (alpha 0.80, K 5, c 0.04)")
    r.append(_check("expected tokens per cycle", spec_expected_tokens(0.8, 5), 3.69))
    r.append(_check("net speedup", spec_speedup(0.8, 5, 0.04, 1.05), 2.95))

    print("4.2 Attention matrix at 128,000 tokens, 32 heads, BF16")
    r.append(_check("S x S matrix (GB)", 128_000 ** 2 * 32 * 2 / GB, 1048))

    print("5.5 Cost per million tokens (8x B200 at $48/hr, 24,000 tok/s)")
    r.append(_check("$ per 1M output tokens", cost_per_million_tokens(48, 24_000), 0.556))

    print("6.3 Drill 1: KV capacity")
    per_req = kv_cache_bytes(80, 8, 128, 16_384, 1, 1)
    r.append(_check("concurrent 16K requests", math.floor((160 * 0.85 - 70) * GB / per_req), 24))
    print("6.3 Drill 2: decode speed limit (32B, W4A16, H200)")
    r.append(_check("batch-1 tok/s", 1 / decode_step_time(32e9 * 0.5, 0, 4.8 * TB, 0.8), 240))
    r.append(_check("B* (W4A16)", critical_batch(0.5, 989 * TFLOPS, 4.8 * TB), 52))
    r.append(_check("B* (BF16, same GPU)", critical_batch(2, 989 * TFLOPS, 4.8 * TB), 206))
    print("6.3 Drill 3: TP=8 all-reduce")
    m = 64 * 8192 * 2
    r.append(_check("bytes per GPU (MB)", ring_allreduce_bytes(m, 8) / 1e6, 1.835))
    r.append(_check("bandwidth time (microseconds)", comm_time(ring_allreduce_bytes(m, 8), 450 * GB) * 1e6, 4.1))
    r.append(_check("per token at 15 microseconds x 160 (ms)", 160 * 15e-6 * 1e3, 2.4))
    print("6.3 Drill 4: MLA KV transfer")
    mla = mla_kv_cache_bytes(61, 576, 32_768)
    r.append(_check("MLA KV (GB)", mla / GB, 2.30))
    r.append(_check("transfer at 42.5 GB/s (ms)", comm_time(mla, 42.5 * GB) * 1e3, 54))
    print("6.3 Drill 5: Little's Law")
    wsys = 0.5 + 500 * 0.025
    r.append(_check("concurrent requests", littles_law(50, wsys), 650))
    r.append(_check("replicas with 30% headroom", math.ceil(50 * 500 / 5000 * 1.3), 7))

    print(f"\n{sum(r)} of {len(r)} worked examples match the handbook.")
    return all(r)


if __name__ == "__main__":
    raise SystemExit(0 if run_examples() else 1)
