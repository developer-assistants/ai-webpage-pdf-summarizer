# Contributing to ai-webpage-pdf-summarizer

Pull requests and issue reports that add missing entries or fix outdated details are welcome.

1. Keep `data/*.csv` column headers intact.
2. Keep `tools/` scripts standard-library Python 3.9+ only.
3. Verify locally before opening a PR:

```bash
python3 tools/prompt_builder.py --doc "SEC 10-K" --mode risks
```