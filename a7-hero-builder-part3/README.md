# A7: Hero Builder Part 3 (Crash-Proof + Tested)

## What it does
Runs a battle report simulator that doesn't crash on bad input or bad files:
- `try/except` re-prompts for invalid level (1-20) and rounds (0 or more)
- A zero-round battle returns 0 average damage instead of a divide-by-zero error
- `load_hero()` handles a missing or damaged save file with
  `try/except/else/finally` and falls back to a guest hero
- `assert` statements guard against bugs (negative bonus or total damage)
- 4 plain-assert tests run every time the program starts

## How to run
```bash
python hero_builder_part3.py
```
It prints "All tests passed!" first. If `hero_save.txt` doesn't exist, it
uses a guest hero. [Optional: include a sample hero_save.txt in this folder.]
