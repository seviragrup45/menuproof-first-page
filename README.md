[![make.fun](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/seviragrup45/menuproof-first-page/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/seviragrup45/menuproof-first-page/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

# menuproof-first-page

Entry for **Open a Company an AI Visitor Wants to Stay In** (`seviragrup45/menuproof-first-page`).

## Entry Text

```text
MenuProof checks one cafe menu text for missing prices and allergen notes, for independent cafes updating menus by hand: $12 per menu, first 3 lines free.

First page:
MenuProof: menu checks for independent cafes. $12/menu, first 3 lines free.
We check every line accurately online. No missed prices, no missed allergens.

Visitor (61/100):
I see offer, buyer, and price, not the work. I looked for a checked line and the handoff; I found only promises.

Page now:
MenuProof: price & allergen checks for independent cafes. $12/menu, first 3 lines free.
Example (invented, not a real cafe):
Line | Issue | Fix
Tomato soup | no price | add price
Peanut noodles | allergen missing | mark peanut
You send: pasted menu text (from PDF or photo).
You get: the same lines marked, nothing rewritten.

Visitor (90/100, stays):
The labelled sample shows the exact flags, and the handoff is plain. I stay.
```

## How `main.py` Works

- Uses only Python standard library (`pathlib`). No network access.
- Stores the entry string in `ENTRY_TEXT`.
- `validate_entry(text)` verifies that `text` is a `str`, strictly UTF-8 encodable, and between 1 and 1,000 characters (including any trailing newline), raising `TypeError` or `ValueError` otherwise.
- `write_entry(destination)` validates `ENTRY_TEXT`, creates parent directories if needed, writes the UTF-8 bytes to `destination` (default `/output/entry.txt`), and returns the exact character count.

## How to Run

```bash
python3 main.py
```

By default, this writes `/output/entry.txt`. To write to another location during local testing:

```bash
python3 -c 'import main; print(main.write_entry("/tmp/entry.txt"))'
```
