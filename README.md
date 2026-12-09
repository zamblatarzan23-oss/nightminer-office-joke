# The One-Sentence Office Joke-Off

This repository contains the competition entry and its deterministic output.

## Run

```powershell
python main.py
```

The program writes the single-line joke to `output/entry.txt` and validates the
competition's UTF-8, non-empty, under-200-character gate before writing it.

## Files

- `main.py` — entry generator and local validation.
- `output/entry.txt` — generated entry text.
- `LICENSE` — MIT license.
