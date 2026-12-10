# A7: Hero Builder Part 3 (Crash-Proof + Tested)

## What it does
Runs a battle report simulator that doesn't crash on bad input or bad files:
- `try/except` re-prompts for invalid level (1-20) and rounds (0 or more)
- A zero-round battle returns 0 average damage instead of a divide-by-zero error
- `load_hero()` handles a missing or damaged save file with
  `try/except/else/finally` and falls back to a guest hero
- `assert` statements guard against bugs (negative bonus or total damage)
- 4 plain-assert tests run every time the program starts

## Resume
Hardened a Python battle simulator with try/except/else/finally so invalid input, zero-round battles, and missing or damaged save files never crash it.

## How to run
```bash
python hero_builder_part3.py
```
It prints "All tests passed!" first. If `hero_save.txt` doesn't exist, it
uses a guest hero. [Optional: include a sample hero_save.txt in this folder.]

## Screenshot
![A7 running](screenshot.png)

## Discussion
Code should raise an exception when something unexpected happens during normal program execution, such as invalid user input or a missing file. An assertion should be used to check assumptions that should always be true while the program is running, usually during development and testing. Exceptions help handle errors that could happen during normal use, while assertions help catch mistakes in the code.
