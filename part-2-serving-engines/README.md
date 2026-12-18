**[🏠 Home](../README.md)** · **[🧮 Formulas](../formulas.md)** · **[📖 Glossary](../glossary.md)** · **[📋 Cheat sheets](../cheat-sheets.md)**

# Part II: Core Serving Algorithms & Modern Engine Architecture

<sub>PART II • 15 → 35</sub>

Inside the request lifecycle, continuous batching, chunked prefill, PagedAttention, RadixAttention, hierarchical KV pools, grammar-constrained decoding, and serving engine internals.

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20II%3A%20Core%20Serving%20Algorithms%20%26%20Modern%20Engine%20Architecture%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Inside%20the%20request%20lifecycle%2C%20continuous%20batching%2C%20chunked%20prefill%2C%20PagedAttention%2C%20RadixAttention%2C%20hierarchical%20KV%20pools%2C%20grammar-constrained%20decoding%2C%20and%20serving%20engine%20internals.%20Sections%3A%20Full%20Request%20Lifecycle%20Inside%20a%20Production%20Serving%20Engine%3B%20Batching%20Evolution%3A%20Static%20%E2%86%92%20Continuous%20%E2%86%92%20Chunked%20Prefill%3B%20Virtualized%20KV%20Memory%3A%20PagedAttention%20%26%20vAttention%3B%20Prefix%20Caching%2C%20RadixAttention%20%26%20Cluster-Wide%20Hierarchical%20KV%20Pools%3B%20Zero-Overhead%20Constrained%20Decoding%20%26%20Structured%20Outputs%3B%20Architectural%20Comparison%20of%20Modern%20Serving%20Engines%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=I%20am%20a%20complete%20beginner%20learning%20LLM%20inference%20engineering.%20Assume%20I%20have%20no%20engineering%20degree.%20Use%20very%20simple%20words%20and%20short%20sentences%2C%20and%20define%20every%20term%20and%20symbol%20the%20first%20time%20you%20use%20it.%20Explain%20this%20step%20by%20step%3A%20what%20it%20is%2C%20why%20it%20matters%2C%20a%20real-life%20analogy%2C%20then%20a%20tiny%20example%20with%20small%20numbers.%20Topic%3A%20%22Part%20II%3A%20Core%20Serving%20Algorithms%20%26%20Modern%20Engine%20Architecture%22%20%28LLM%20inference%20engineering%20handbook%29.%20The%20text%20says%3A%20%22Inside%20the%20request%20lifecycle%2C%20continuous%20batching%2C%20chunked%20prefill%2C%20PagedAttention%2C%20RadixAttention%2C%20hierarchical%20KV%20pools%2C%20grammar-constrained%20decoding%2C%20and%20serving%20engine%20internals.%20Sections%3A%20Full%20Request%20Lifecycle%20Inside%20a%20Production%20Serving%20Engine%3B%20Batching%20Evolution%3A%20Static%20%E2%86%92%20Continuous%20%E2%86%92%20Chunked%20Prefill%3B%20Virtualized%20KV%20Memory%3A%20PagedAttention%20%26%20vAttention%3B%20Prefix%20Caching%2C%20RadixAttention%20%26%20Cluster-Wide%20Hierarchical%20KV%20Pools%3B%20Zero-Overhead%20Constrained%20Decoding%20%26%20Structured%20Outputs%3B%20Architectural%20Comparison%20of%20Modern%20Serving%20Engines%22)

| # | Section | What's inside |
|---|---|---|
| **2.1** | **[Full Request Lifecycle Inside a Production Serving Engine](2.1-request-lifecycle.md)** | — |
| **2.2** | **[Batching Evolution: Static → Continuous → Chunked Prefill](2.2-batching-and-chunked-prefill.md)** | — |
| **2.3** | **[Virtualized KV Memory: PagedAttention & vAttention](2.3-pagedattention-and-vattention.md)** | How PagedAttention Works (OS Virtual Memory Applied to GPU HBM) |
| **2.4** | **[Prefix Caching, RadixAttention & Cluster-Wide Hierarchical KV Pools](2.4-prefix-caching-and-kv-pools.md)** | Block-Hash Prefix Caching vs. RadixAttention · Breaking Cache Islands: Hierarchical & Cluster-Wide KV Pooling |
| **2.5** | **[Zero-Overhead Constrained Decoding & Structured Outputs](2.5-constrained-decoding.md)** | — |
| **2.6** | **[Architectural Comparison of Modern Serving Engines](2.6-serving-engines-compared.md)** | — |

---

<div align="center">

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/llm-inference-engineering?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/llm-inference-engineering)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · [Report a mistake](https://github.com/RitOnchain/llm-inference-engineering/issues/new/choose)</sub>

</div>
