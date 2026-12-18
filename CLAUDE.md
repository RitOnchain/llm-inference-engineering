# CLAUDE.md

**llm-inference-engineering**: a complete handbook on LLM inference engineering, from absolute zero to frontier scale,
by @RitOnchain. Seven parts, 36 section pages, with Claude and ChatGPT "explain in simple words" buttons on everything.

- The section pages (`part-*/N.N-*.md`) carry the handbook's own text. Do not reword, shorten or drop anything.
  Fix an error only with a short `📝` note next to it, and add the number to `calculators/inference_math.py`.
- Formula boxes stay as ```` ```text ```` blocks exactly as written. The LaTeX versions live in `formulas.md`.
- Every explain button is a pair: Claude (`https://claude.ai/new?q=`) and ChatGPT (`https://chatgpt.com/?q=`) with the
  same URL-encoded prompt. The prompt says the reader is a beginner and includes the topic and a short quote of the
  text. Keep every link under 2,000 characters. `scripts/check.py` enforces the pairs and the length.
- Each page starts with the nav line and ends with the footer; keep both.
- `python scripts/check.py` checks links, images, anchors, button pairs and section count.
  `python calculators/inference_math.py` re-runs every worked example. `python scripts/banner.py` redraws the banner.
- No third-party links in the pages. The only outside links are the author's (X, hft.md, quants.md) and the buttons.
- Plain English, short sentences, no hype in anything new that is added.
