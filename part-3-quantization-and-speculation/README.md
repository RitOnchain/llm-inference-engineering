**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# Part III: Quantization, Compression & Speculative Acceleration

<sub>PART III • 35 → 55</sub>

Shattering the memory-bandwidth wall from both sides: shrinking bytes moved per weight/KV element and multiplying tokens committed per memory sweep.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20III%3A%20Quantization%2C%20Compression%20%26%20Speculative%20Acceleration%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Shattering%20the%20memory-bandwidth%20wall%20from%20both%20sides%3A%20shrinking%20bytes%20moved%20per%20weight%2FKV%20element%20and%20multiplying%20tokens%20committed%20per%20memory%20sweep.%20Sections%3A%20Production%20Quantization%3A%20The%20Minimum%20Viable%20Baseline%20%26%20Precision%20Landscape%3B%20Post-Training%20Quantization%20%28PTQ%29%20Algorithms%20%26%20Outlier%20Mathematics%3B%20Speculative%20Decoding%3A%20From%20First%20Principles%20to%202026%20Frontier%3B%20Pruning%2C%20Distillation%20%26%20Architecture-Level%20Acceleration%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20III%3A%20Quantization%2C%20Compression%20%26%20Speculative%20Acceleration%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Shattering%20the%20memory-bandwidth%20wall%20from%20both%20sides%3A%20shrinking%20bytes%20moved%20per%20weight%2FKV%20element%20and%20multiplying%20tokens%20committed%20per%20memory%20sweep.%20Sections%3A%20Production%20Quantization%3A%20The%20Minimum%20Viable%20Baseline%20%26%20Precision%20Landscape%3B%20Post-Training%20Quantization%20%28PTQ%29%20Algorithms%20%26%20Outlier%20Mathematics%3B%20Speculative%20Decoding%3A%20From%20First%20Principles%20to%202026%20Frontier%3B%20Pruning%2C%20Distillation%20%26%20Architecture-Level%20Acceleration%22)

| # | Section | What's inside |
|---|---|---|
| **3.1** | **[Production Quantization: The Minimum Viable Baseline & Precision Landscape](3.1-production-quantization.md)** | — |
| **3.2** | **[Post-Training Quantization (PTQ) Algorithms & Outlier Mathematics](3.2-ptq-algorithms.md)** | 1. GPTQ & MR-GPTQ (Second-Order Hessian Error Compensation) · 2. AWQ (Activation-Aware Weight Quantization) · 3. SmoothQuant & SpinQuant / QuaRot (Suppressing Activation Outliers) · 4. Dequantization-Fused Kernels (Marlin Principles) · 5. Quantization Calibration & Regression Testing Checklist |
| **3.3** | **[Speculative Decoding: From First Principles to 2026 Frontier](3.3-speculative-decoding.md)** | Exact Speedup Formula & The Batch-Size Wall · Evolution of Drafting Architectures (2024 → 2026 Frontier) · Tree-Based Verification & Speculative Constrained Decoding |
| **3.4** | **[Pruning, Distillation & Architecture-Level Acceleration](3.4-pruning-and-distillation.md)** | — |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
