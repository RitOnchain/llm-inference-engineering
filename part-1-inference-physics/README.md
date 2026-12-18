**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# Part I: Foundations & Physics of LLM Inference Engineering

<sub>PART I • 1 → 15</sub>

What frontier inference engineers actually build, why prefill and decode obey opposite physical laws, GPU silicon architecture, and KV cache scaling.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20I%3A%20Foundations%20%26%20Physics%20of%20LLM%20Inference%20Engineering%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22What%20frontier%20inference%20engineers%20actually%20build%2C%20why%20prefill%20and%20decode%20obey%20opposite%20physical%20laws%2C%20GPU%20silicon%20architecture%2C%20and%20KV%20cache%20scaling.%20Sections%3A%20What%20an%20LLM%20Inference%20Engineer%20Actually%20Does%3B%20Autoregressive%20Generation%20Mechanics%3A%20Prefill%20vs.%20Decode%3B%20Core%20Serving%20Metrics%2C%20SLOs%2C%20and%20Goodput%3B%20GPU%20Hardware%20Architecture%20for%20Inference%3A%20Hopper%20vs.%20Blackwell%3B%20The%20Roofline%20Model%20in%20Practice%3B%20KV%20Cache%20Architecture%2C%20Scaling%20%26%20Compression%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20I%3A%20Foundations%20%26%20Physics%20of%20LLM%20Inference%20Engineering%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22What%20frontier%20inference%20engineers%20actually%20build%2C%20why%20prefill%20and%20decode%20obey%20opposite%20physical%20laws%2C%20GPU%20silicon%20architecture%2C%20and%20KV%20cache%20scaling.%20Sections%3A%20What%20an%20LLM%20Inference%20Engineer%20Actually%20Does%3B%20Autoregressive%20Generation%20Mechanics%3A%20Prefill%20vs.%20Decode%3B%20Core%20Serving%20Metrics%2C%20SLOs%2C%20and%20Goodput%3B%20GPU%20Hardware%20Architecture%20for%20Inference%3A%20Hopper%20vs.%20Blackwell%3B%20The%20Roofline%20Model%20in%20Practice%3B%20KV%20Cache%20Architecture%2C%20Scaling%20%26%20Compression%22)

| # | Section | What's inside |
|---|---|---|
| **1.1** | **[What an LLM Inference Engineer Actually Does](1.1-what-an-inference-engineer-does.md)** | — |
| **1.2** | **[Autoregressive Generation Mechanics: Prefill vs. Decode](1.2-prefill-vs-decode.md)** | Exact Per-Token FLOPs & Memory Traffic Breakdown |
| **1.3** | **[Core Serving Metrics, SLOs, and Goodput](1.3-serving-metrics-and-goodput.md)** | — |
| **1.4** | **[GPU Hardware Architecture for Inference: Hopper vs. Blackwell](1.4-gpu-hardware-hopper-vs-blackwell.md)** | Architectural Shifts from Hopper (H100/H200) to Blackwell (B200/GB200/GB300) |
| **1.5** | **[The Roofline Model in Practice](1.5-roofline-in-practice.md)** | — |
| **1.6** | **[KV Cache Architecture, Scaling & Compression](1.6-kv-cache.md)** | Architectural KV Reduction Techniques |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
