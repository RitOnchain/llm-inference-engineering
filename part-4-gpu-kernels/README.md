**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# Part IV: GPU Kernel Engineering, Compilers & Systematic Profiling

<sub>PART IV • 55 → 75</sub>

Mastering CUDA execution, FlashAttention 1–4, FlashDecoding/FlashInfer, Triton & CUTLASS/CuTe, CUDA Graphs, and Nsight profiling.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20IV%3A%20GPU%20Kernel%20Engineering%2C%20Compilers%20%26%20Systematic%20Profiling%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Mastering%20CUDA%20execution%2C%20FlashAttention%201%E2%80%934%2C%20FlashDecoding%2FFlashInfer%2C%20Triton%20%26%20CUTLASS%2FCuTe%2C%20CUDA%20Graphs%2C%20and%20Nsight%20profiling.%20Sections%3A%20The%20CUDA%20Execution%20Model%20for%20Inference%20Engineers%3B%20FlashAttention%20Evolution%20%28FA1%20%E2%86%92%20FA2%20%E2%86%92%20FA3%20%E2%86%92%20FA4%29%3B%20Decode-Specific%20Attention%20Kernels%3A%20FlashDecoding%2C%20PagedAttention%20%26%20FlashInfer%3B%20Triton%20vs.%20CUTLASS%2FCuTe%20vs.%20Raw%20CUDA%2FPTX%20%26%20Kernel%20Fusion%3B%20Eliminating%20CPU%20Overhead%3A%20CUDA%20Graphs%20%26%20Async%20Scheduling%3B%20Systematic%20GPU%20Profiling%3A%20Nsight%20Systems%20%28nsys%29%20%26%20Nsight%20Compute%20%28ncu%29%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20IV%3A%20GPU%20Kernel%20Engineering%2C%20Compilers%20%26%20Systematic%20Profiling%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Mastering%20CUDA%20execution%2C%20FlashAttention%201%E2%80%934%2C%20FlashDecoding%2FFlashInfer%2C%20Triton%20%26%20CUTLASS%2FCuTe%2C%20CUDA%20Graphs%2C%20and%20Nsight%20profiling.%20Sections%3A%20The%20CUDA%20Execution%20Model%20for%20Inference%20Engineers%3B%20FlashAttention%20Evolution%20%28FA1%20%E2%86%92%20FA2%20%E2%86%92%20FA3%20%E2%86%92%20FA4%29%3B%20Decode-Specific%20Attention%20Kernels%3A%20FlashDecoding%2C%20PagedAttention%20%26%20FlashInfer%3B%20Triton%20vs.%20CUTLASS%2FCuTe%20vs.%20Raw%20CUDA%2FPTX%20%26%20Kernel%20Fusion%3B%20Eliminating%20CPU%20Overhead%3A%20CUDA%20Graphs%20%26%20Async%20Scheduling%3B%20Systematic%20GPU%20Profiling%3A%20Nsight%20Systems%20%28nsys%29%20%26%20Nsight%20Compute%20%28ncu%29%22)

| # | Section | What's inside |
|---|---|---|
| **4.1** | **[The CUDA Execution Model for Inference Engineers](4.1-cuda-execution-model.md)** | — |
| **4.2** | **[FlashAttention Evolution (FA1 → FA2 → FA3 → FA4)](4.2-flashattention.md)** | The Core Algorithm: SRAM Tiling + Online Safe Softmax |
| **4.3** | **[Decode-Specific Attention Kernels: FlashDecoding, PagedAttention & FlashInfer](4.3-decode-attention-kernels.md)** | — |
| **4.4** | **[Triton vs. CUTLASS/CuTe vs. Raw CUDA/PTX & Kernel Fusion](4.4-triton-cutlass-and-kernel-fusion.md)** | Why Kernel Fusion Matters: Worked Memory-Traffic Example |
| **4.5** | **[Eliminating CPU Overhead: CUDA Graphs & Async Scheduling](4.5-cuda-graphs-and-async-scheduling.md)** | — |
| **4.6** | **[Systematic GPU Profiling: Nsight Systems (nsys) & Nsight Compute (ncu)](4.6-profiling-nsys-and-ncu.md)** | — |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
