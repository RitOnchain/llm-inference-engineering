**[🏠 Home](README.md)** · **[📖 Glossary](glossary.md)** · **[📋 Cheat sheets](cheat-sheets.md)** · **[🧮 Calculators](calculators/README.md)**

# 🧮 Every formula on one page

All the formulas from the handbook, in order, in proper maths notation. Each one links back to the section that derives it and explains it with a worked example.

Want to plug in your own numbers? Every formula marked 🐍 is a function in [`calculators/inference_math.py`](calculators/inference_math.py).

## Symbols used everywhere

| Symbol | Meaning |
|---|---|
| $B$ | batch size (requests or tokens processed together) |
| $S$ | sequence length in tokens (prompt + generated) |
| $d$, $d_{model}$ | hidden size of the model |
| $d_h$ | size of one attention head |
| $L$ | number of Transformer layers |
| $n_q$, $n_{kv}$ | number of query heads, number of key/value heads |
| $P$ | number of (active) parameters |
| $V$ | vocabulary size |
| $b$ | bytes per parameter (2 for BF16, 1 for FP8, 0.5 for 4-bit) |
| $I$, $I^*$ | arithmetic intensity, and the hardware ridge point |

---

## Part 0 · Foundations

### Dot product ([0.1](part-0-foundations/0.1-linear-algebra.md))

```math
u \cdot v = \sum_{k=1}^{K} u_k v_k = \lVert u \rVert \, \lVert v \rVert \cos\theta \qquad \text{cost} \approx 2K \text{ FLOPs}
```

### Matrix multiply and the 2MNK law 🐍 ([0.1](part-0-foundations/0.1-linear-algebra.md))

```math
C = AB, \quad A \in \mathbb{R}^{M \times K},\; B \in \mathbb{R}^{K \times N},\; C \in \mathbb{R}^{M \times N}
```

```math
C_{i,j} = \sum_{k=1}^{K} A_{i,k} B_{k,j} \qquad \text{FLOPs(GEMM)} = 2MNK
```

### Safe softmax ([0.2](part-0-foundations/0.2-probability-and-sampling.md))

```math
m = \max_{j} z_j, \qquad l = \sum_{j=1}^{V} e^{z_j - m}, \qquad p_i = \frac{e^{z_i - m}}{l}
```

### Online safe softmax (the heart of FlashAttention) ([0.2](part-0-foundations/0.2-probability-and-sampling.md))

```math
m_0 = -\infty,\; l_0 = 0 \qquad m_{new} = \max(m_{old}, z_k) \qquad l_{new} = l_{old}\, e^{\,m_{old} - m_{new}} + e^{\,z_k - m_{new}}
```

### Sampling ([0.2](part-0-foundations/0.2-probability-and-sampling.md))

```math
\text{Temperature: } p_i(T) = \mathrm{softmax}(z_i / T) \qquad \text{Top-K: } p'_i = \frac{p_i}{\sum_{j \in \mathrm{TopK}} p_j} \qquad \text{Min-P: keep } p_i \ge p_{min} \cdot \max_j p_j
```

### Cross-entropy, perplexity, KL divergence ([0.2](part-0-foundations/0.2-probability-and-sampling.md))

```math
H(x) = -\frac{1}{N} \sum_{t=1}^{N} \ln P(x_t \mid x_{<t}) \qquad \mathrm{PPL} = e^{H(x)} \qquad D_{KL}(P \,\|\, Q) = \sum_{v=1}^{V} P(v) \ln \frac{P(v)}{Q(v)} \ge 0
```

Production rule: $D_{KL}(P_{BF16} \,\|\, Q_{quant}) < 0.01$ nats per token means near-lossless quantization.

### Lossless speculative sampling ([0.2](part-0-foundations/0.2-probability-and-sampling.md))

```math
\alpha(x) = \min\!\left(1, \frac{p(x)}{q(x)}\right) \qquad p_{res}(x) = \frac{\max(0,\, p(x) - q(x))}{Z}, \quad Z = \sum_y \max(0,\, p(y) - q(y))
```

```math
P(\text{output} = x) = \min(q(x), p(x)) + \max(0,\, p(x) - q(x)) = p(x)
```

### Floating-point value ([0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md))

```math
\text{bias} = 2^{e-1} - 1 \qquad \text{normal: } (-1)^S \cdot 2^{E - \text{bias}} \cdot \left(1 + \frac{M}{2^m}\right) \qquad \text{subnormal: } (-1)^S \cdot 2^{1 - \text{bias}} \cdot \frac{M}{2^m}
```

### Quantization ([0.3](part-0-foundations/0.3-floating-point-and-quantization-math.md))

```math
\text{Symmetric: } s = \frac{\max |X|}{Q_{max}}, \quad q = \mathrm{clamp}\!\left(\mathrm{round}\!\left(\tfrac{X}{s}\right), -Q_{max}, Q_{max}\right), \quad \hat{X} = s\,q
```

```math
\text{Affine: } s = \frac{\max X - \min X}{2^b - 1}, \quad z = \mathrm{round}\!\left(-\tfrac{\min X}{s}\right), \quad q = \mathrm{clamp}\!\left(\mathrm{round}\!\left(\tfrac{X}{s}\right) + z,\, 0,\, 2^b - 1\right), \quad \hat{X} = s\,(q - z)
```

```math
\text{Microscaling: } X_{block} \approx S_{tensor} \cdot S_{block} \cdot \mathrm{FP4}(q_i) \qquad \mathrm{SQNR_{dB}} = 10 \log_{10} \frac{\mathbb{E}[X^2]}{\mathbb{E}[(X - \hat{X})^2]}
```

### Normalization ([0.4](part-0-foundations/0.4-transformer-math.md))

```math
\text{LayerNorm: } y = \gamma \, \frac{x - \mu}{\sqrt{\sigma^2 + \epsilon}} + \beta \qquad \text{RMSNorm: } \mathrm{rms}(x) = \sqrt{\frac{1}{d} \sum_{i=1}^{d} x_i^2 + \epsilon}, \quad y = \gamma \, \frac{x}{\mathrm{rms}(x)}
```

### RoPE ([0.4](part-0-foundations/0.4-transformer-math.md))

```math
\begin{bmatrix} x'_0 \\ x'_1 \end{bmatrix} = \begin{bmatrix} \cos(m\theta_k) & -\sin(m\theta_k) \\ \sin(m\theta_k) & \cos(m\theta_k) \end{bmatrix} \begin{bmatrix} x_0 \\ x_1 \end{bmatrix}, \qquad \theta_k = \text{base}^{-2k/d_h}
```

```math
(R_m q)^{\top} (R_n k) = q^{\top} R_{n-m}\, k
```

### Attention and MLA ([0.4](part-0-foundations/0.4-transformer-math.md))

```math
\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d_h}} + M_{causal}\right) V
```

```math
\text{MLA: } c_{KV} = X W_{DKV}, \quad K_{nope} = c_{KV} W_{UK}, \quad V = c_{KV} W_{UV} \qquad Q K_{nope}^{\top} = \big(X (W_Q W_{UK}^{\top})\big)\, c_{KV}^{\top}
```

### SwiGLU and MoE ([0.4](part-0-foundations/0.4-transformer-math.md))

```math
\mathrm{SwiGLU}(x) = \big(\mathrm{SiLU}(x W_{gate}) \odot (x W_{up})\big) W_{down}, \qquad \mathrm{SiLU}(u) = \frac{u}{1 + e^{-u}}
```

```math
\text{params} = 3\, d_{model}\, d_{ff} \qquad \text{FLOPs per token} = 6\, d_{model}\, d_{ff}
```

```math
g(x) = \mathrm{softmax}\big(\mathrm{TopK}(x W_{router}, K)\big) \qquad \mathrm{MoE}(x) = \mathrm{SharedFFN}(x) + \sum_{e \in \mathrm{TopK}} g_e(x)\, \mathrm{Expert}_e(x)
```

### Roofline and critical batch size 🐍 ([0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md))

```math
I = \frac{\text{FLOPs}}{\text{Bytes moved}} \qquad I^* = \frac{\text{Peak compute}}{\text{Peak HBM bandwidth}} \qquad \mathrm{Perf}(I) = \min(\text{Peak compute},\; I \cdot \text{Peak bandwidth})
```

```math
B^* = \frac{b}{2}\, I^* = \frac{b}{2} \cdot \frac{\text{Peak compute}}{\text{Peak HBM bandwidth}}
```

### KV cache size 🐍 ([0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md))

```math
\text{KV bytes} = 2 \times L \times n_{kv} \times d_h \times S \times B \times \text{bytes per element}
```

For MLA, replace $2\, n_{kv}\, d_h$ with $d_c + d_{rope}$.

### Communication volume per GPU 🐍 ([0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md))

```math
\text{All-gather} = \text{Reduce-scatter} = \frac{N-1}{N} M \qquad \text{All-reduce} = 2\,\frac{N-1}{N} M
```

```math
\text{MoE all-to-all} \approx \frac{N-1}{N}\, T\, K\, d_{model} \times \text{bytes per element} \qquad T_{comm} = \alpha_{latency} + \frac{\text{Bytes per GPU}}{\text{Link bandwidth}}
```

### Queueing 🐍 ([0.5](part-0-foundations/0.5-hardware-roofline-and-queueing.md))

```math
\text{Little's Law: } L_{concurrent} = \lambda W \qquad \text{M/G/1: } W_{queue} = \frac{\rho}{1 - \rho} \cdot \frac{1 + C_v^2}{2} \cdot \mathbb{E}[S_{service}], \quad \rho = \frac{\lambda}{\mu}
```

---

## Part I · Inference physics

### Prefill and decode time 🐍 ([1.2](part-1-inference-physics/1.2-prefill-vs-decode.md))

```math
\text{FLOPs}_{linear} \approx 2P \text{ per token} \qquad \text{FLOPs}_{attn} \approx 2 L S^2 d
```

```math
T_{prefill} \ge \frac{2PS + 2LS^2 d}{\mathrm{MFU} \times \text{Peak FLOPs}} \qquad T_{decode\ step} \ge \frac{P \cdot b_w + 2 L\, n_{kv}\, d_h\, S\, B \cdot b_{kv}}{\mathrm{MBU} \times \text{Peak HBM bandwidth}}
```

MFU (model FLOPs utilization) is typically 0.55 to 0.75. MBU (memory bandwidth utilization) is typically 0.70 to 0.85.

### Serving metrics ([1.3](part-1-inference-physics/1.3-serving-metrics-and-goodput.md))

```math
\mathrm{TPOT} = \frac{\mathrm{E2E} - \mathrm{TTFT}}{N_{out} - 1} \qquad \mathrm{E2E} = \mathrm{TTFT} + (N_{out} - 1) \times \mathrm{TPOT}
```

---

## Part II · Serving engines

### PagedAttention waste 🐍 ([2.3](part-2-serving-engines/2.3-pagedattention-and-vattention.md))

```math
\text{max waste} = B_{block} - 1 \text{ tokens} \qquad \text{average waste} = \frac{B_{block}}{2} \text{ tokens per sequence}
```

### Block-hash prefix caching ([2.4](part-2-serving-engines/2.4-prefix-caching-and-kv-pools.md))

```math
\mathrm{hash}(\text{block}_k) = H\big(\mathrm{hash}(\text{block}_{k-1}) \,\|\, \text{tokens}_k\big)
```

---

## Part III · Quantization and speculation

### GPTQ ([3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md))

```math
H = 2XX^{\top} + \lambda I \qquad e_q = \frac{w_q - \mathrm{quant}(w_q)}{[H^{-1}]_{q,q}} \qquad \delta W = -e_q \cdot [H^{-1}]_{q,\; q+1:}
```

### AWQ and SmoothQuant ([3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md))

```math
y = Wx = \big(W \,\mathrm{diag}(s)\big)\big(\mathrm{diag}(s)^{-1} x\big) \qquad s_j = \frac{\max(|X_j|)^{\alpha}}{\max(|W_j|)^{1-\alpha}}
```

### Rotation (SpinQuant, QuaRot) ([3.2](part-3-quantization-and-speculation/3.2-ptq-algorithms.md))

```math
(XQ)(Q^{\top} W) = XW \qquad \text{when } Q^{\top} Q = I
```

### Speculative decoding speedup 🐍 ([3.3](part-3-quantization-and-speculation/3.3-speculative-decoding.md))

```math
\mathbb{E}[\text{tokens}] = \frac{1 - \alpha^{K+1}}{1 - \alpha} \qquad T_{cycle} = K c + T_{verify}(B, K) \qquad \text{Speedup} = \frac{\mathbb{E}[\text{tokens}]}{T_{cycle}}
```

---

## Part IV · GPU kernels

### FlashAttention IO complexity ([4.2](part-4-gpu-kernels/4.2-flashattention.md))

```math
\text{Standard attention: } \Theta(Sd + S^2) \text{ HBM accesses} \qquad \text{FlashAttention: } \Theta\!\left(\frac{S^2 d^2}{M}\right)
```

### FlashDecoding merge ([4.3](part-4-gpu-kernels/4.3-decode-attention-kernels.md))

```math
\mathrm{LSE}_p = m_p + \ln(l_p)
```

---

## Part V · Distributed and production

### Cost per million tokens 🐍 ([5.5](part-5-distributed-and-production/5.5-benchmarking-and-unit-economics.md))

```math
\text{Cost per 1M output tokens} = \frac{\text{GPU hourly cost} \times \text{GPUs} / 3600}{\text{Goodput (output tok/s)} / 1{,}000{,}000}
```

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md)</sub>

</div>
