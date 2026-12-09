# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Bogdan Slavu
# Date: 10/5/2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random

def create_hero(name, role="Warrior"):
    return f"{name} the {role}"

def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level
    
playing = True

while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        name = input("Enter hero name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")
        if use_default.upper() == "Y":
            result = create_hero(name)
        else:
            role = input("Enter role: ")
            result = create_hero(name, role)
        print(result + " has entered the realm!")
    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")
        if use_default.upper() == "Y":
            damage, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            damage, message = roll_damage(weapon, bonus)
        print(message)
    elif choice == "3":
        current_level = int(input("Enter current level: "))
        use_default = input("Use default XP (50)? (Y/N): ")
        if use_default.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)
        if new_level > current_level:
            print(f"Level up! You are now level {new_level}.")
        else:
            print(f"You remain at level {new_level}.")
    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False
    else:
        print("Invalid option. Please choose 1, 2, 3, or Q.")