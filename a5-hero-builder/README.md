# A5: Hero Builder Toolkit

## What it does
A menu-driven RPG toolkit built from three reusable functions:
- `create_hero(name, role="Warrior")` returns a hero title with a default role
- `roll_damage(weapon, bonus=0)` returns a random 1-10 roll plus an optional bonus
- `level_up(current_level, xp_earned=50)` levels the hero up when XP reaches level x 100

Each function returns its result instead of printing it, and a menu loop
lets the player use the toolkit repeatedly.

## Resume
Built modular Python functions (default role, optional bonus, default XP) that can be called independently by any part of a program.

## How to run
```bash
python hero_builder.py
```
Choose 1, 2, or 3 from the menu, or Q to quit.

## Screenshot
![A5 running](screenshot.png)

## Discussion
Well-designed functions return values instead of printing them because returned values can be reused in other parts of a program. Printing only displays information to the user, while returning allows the result to be stored, modified, or passed to another function. This makes code more flexible, reusable, and easier to test and debug.
