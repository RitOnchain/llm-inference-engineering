import triton
import triton.language as tl

@triton.jit
def fused_add_rmsnorm_fp8_kernel(
    x_ptr, res_ptr, w_ptr, out_fp8_ptr, scale_ptr,
    stride_row, N: tl.constexpr, eps: tl.constexpr, BLOCK_N: tl.constexpr
):
    row = tl.program_id(0)
    cols = tl.arange(0, BLOCK_N)
    mask = cols < N

    # 1. Single coalesced HBM read of x and residual
    x = tl.load(x_ptr + row * stride_row + cols, mask=mask, other=0.0).to(tl.float32)
    r = tl.load(res_ptr + row * stride_row + cols, mask=mask, other=0.0).to(tl.float32)
    h = x + r
    tl.store(res_ptr + row * stride_row + cols, h.to(tl.bfloat16), mask=mask)

    # 2. RMSNorm entirely in registers (zero intermediate HBM traffic)
    rms = tl.rsqrt(tl.sum(h * h, axis=0) / N + eps)
    w = tl.load(w_ptr + cols, mask=mask, other=0.0).to(tl.float32)
    y = h * rms * w

    # 3. Per-token dynamic FP8 E4M3 scaling (max finite = 448.0)
    amax = tl.max(tl.abs(y), axis=0)
    scale = tl.maximum(amax / 448.0, 1e-12)
    y_fp8 = tl.clamp(y / scale, -448.0, 448.0).to(tl.float8e4nv)

    tl.store(out_fp8_ptr + row * stride_row + cols, y_fp8, mask=mask)
    tl.store(scale_ptr + row, scale)
