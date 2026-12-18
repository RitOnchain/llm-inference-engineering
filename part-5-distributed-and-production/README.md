**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# Part V: Distributed Inference, MoE Scaling & Production Systems

<sub>PART V • 75 → 100</sub>

Multi-GPU parallelism, Wide & Elastic Expert Parallelism, Disaggregated Prefill-Decode clusters, KV-aware routing, unit economics, and production triage playbooks.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20V%3A%20Distributed%20Inference%2C%20MoE%20Scaling%20%26%20Production%20Systems%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Multi-GPU%20parallelism%2C%20Wide%20%26%20Elastic%20Expert%20Parallelism%2C%20Disaggregated%20Prefill-Decode%20clusters%2C%20KV-aware%20routing%2C%20unit%20economics%2C%20and%20production%20triage%20playbooks.%20Sections%3A%20Parallelism%20Topologies%20%26%20When%20to%20Use%20Each%3B%20Mixture-of-Experts%20%28MoE%29%20Inference%20at%20Frontier%20Scale%3B%20Disaggregated%20Prefill%E2%80%93Decode%20%28PD%29%20Serving%20%26%20Heterogeneous%20GPU%20Lifecycles%3B%20Specialized%20Production%20Serving%20Patterns%3B%20Benchmarking%2C%20Capacity%20Planning%20%26%20Unit%20Economics%3B%20Production%20Reliability%20%26%20Incident%20Debugging%20Playbook%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20V%3A%20Distributed%20Inference%2C%20MoE%20Scaling%20%26%20Production%20Systems%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Multi-GPU%20parallelism%2C%20Wide%20%26%20Elastic%20Expert%20Parallelism%2C%20Disaggregated%20Prefill-Decode%20clusters%2C%20KV-aware%20routing%2C%20unit%20economics%2C%20and%20production%20triage%20playbooks.%20Sections%3A%20Parallelism%20Topologies%20%26%20When%20to%20Use%20Each%3B%20Mixture-of-Experts%20%28MoE%29%20Inference%20at%20Frontier%20Scale%3B%20Disaggregated%20Prefill%E2%80%93Decode%20%28PD%29%20Serving%20%26%20Heterogeneous%20GPU%20Lifecycles%3B%20Specialized%20Production%20Serving%20Patterns%3B%20Benchmarking%2C%20Capacity%20Planning%20%26%20Unit%20Economics%3B%20Production%20Reliability%20%26%20Incident%20Debugging%20Playbook%22)

| # | Section | What's inside |
|---|---|---|
| **5.1** | **[Parallelism Topologies & When to Use Each](5.1-parallelism-topologies.md)** | Megatron Tensor Parallelism: Why Only 2 AllReduces per Layer? |
| **5.2** | **[Mixture-of-Experts (MoE) Inference at Frontier Scale](5.2-moe-at-frontier-scale.md)** | — |
| **5.3** | **[Disaggregated Prefill–Decode (PD) Serving & Heterogeneous GPU Lifecycles](5.3-disaggregated-prefill-decode.md)** | How Disaggregated PD Operates End-to-End |
| **5.4** | **[Specialized Production Serving Patterns](5.4-production-serving-patterns.md)** | — |
| **5.5** | **[Benchmarking, Capacity Planning & Unit Economics](5.5-benchmarking-and-unit-economics.md)** | Designing Realistic Inference Benchmarks |
| **5.6** | **[Production Reliability & Incident Debugging Playbook](5.6-incident-playbook.md)** | — |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
