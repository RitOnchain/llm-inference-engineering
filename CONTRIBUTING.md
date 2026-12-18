# Contributing

Thanks for helping people learn LLM inference engineering.

**Good contributions**
- A number, formula or sentence that is wrong. Say which section, what it says and what it should say, with your working or a source.
- A link or button that does not work.
- A clearer way to explain something to a beginner.

**Rules**
- The section pages are the handbook's own text. Keep the wording unless you are fixing an error, and mark the fix with a short note.
- If you change a number, add or update its check in `calculators/inference_math.py`.
- Every "explain" button comes in a pair: Claude and ChatGPT, with the same prompt. Keep each link under 2,000 characters.
- Plain English, short sentences, no hype.

Run before a PR:

```bash
python scripts/check.py
python calculators/inference_math.py
```
