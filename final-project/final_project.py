# ITSS 3311 Final Project: Text Adventure Game
# Author: Bogdan Slavu
# Date: December 9th, 2026
# Description: This program simulates a text adventure game where the player
#              makes choices to navigate through a story with multiple paths
#              and endings. The story is based on my A1 CYOA assignment: the
#              player finds a Tempus Device and travels either back in time
#              (as a nomad) or forward in time (as an astronaut headed to
#              Mars). There are 8 different endings. The player can go back
#              to a previous choice or restart at any time.


import textwrap  # Python standard library, used to wrap long story text

# ---------- Story data ----------
# Story text for every scene the player can be in.
# Each key is a "path" name (the scene the player is currently at).
STORY = {
    "intro": (
        "You discover a strange glowing machine called the Tempus Device. "
        "It hums with energy and lets its user travel through time. "
        "A dial on the front can be set to the past or the future. "
        "Which way will you go?"
    ),
    "nomad": (
        "The world blurs and you end up as a nomad. Your tribe is busy "
        "preparing for a big day: a hunting party is about to leave, and "
        "the village is also getting ready for a festival."
    ),
    "astronaut": (
        "The world blurs and you end up as an astronaut on a mission to "
        "Mars. The shuttle is on the launch pad and the countdown is "
        "almost over. There is still time to do one thing before takeoff."
    ),
    "hunt": (
        "You head out with your tribe. After following your hunting group "
        "leader, you come across tracks. One of the other members of the "
        "hunting group tells you about a ledge that the group passed, "
        "which would provide a good vantage point for scouting the land ahead."
    ),
    "festival": (
        "As the village waits for the hunting party to get back with the "
        "feast, the celebrations become lively. The village comes together "
        "to play games, play music, and dance. The village shaman begins a "
        "ritual and calls you over to drink his concoction, claiming that "
        "it will allow you to experience the festival to the fullest."
    ),
    "supplies": (
        "You head to the back of the ship, taking note of everything that "
        "should be stocked. You find nothing out of the ordinary there, "
        "but as you head back to the front of the ship, something catches "
        "your eye. One of the pressure control valves is not aligned "
        "correctly."
    ),
    "habitat": (
        "Upon sitting down in the main cabin, you and the rest of the crew "
        "discuss how to build the habitat after landing. Do you take "
        "notes, or try to remember everything?"
    ),
}

# The choices for each scene. Each choice maps the option text to the next
# path. Scenes that are endings do not appear here.

CHOICES = {
    "intro": {
        "Go back in time.": "nomad",
        "Go forward in time.": "astronaut",
    },
    "nomad": {
        "Go hunting with your tribe.": "hunt",
        "Stay in the village and participate in a festival.": "festival",
    },
    "astronaut": {
        "Double check the packed supplies.": "supplies",
        "Take your seat and discuss landing plans with your crew.": "habitat",
    },
    "hunt": {
        "Follow the group and the tracks.": "ending_ambush",
        "Backtrack with the other member to the vantage point.":
            "ending_warning",
    },
    "festival": {
        "Indulge in the shaman's request.": "ending_concoction",
        "Deny the shaman, and continue partying like everyone else.":
            "ending_imposters",
    },
    "supplies": {
        "Fix the valve yourself.": "ending_valve_fixed",
        "Tell the engineer.": "ending_valve_ignored",
    },
    "habitat": {
        "Take notes.": "ending_bad_notes",
        "Rely on your memory.": "ending_good_memory",
    },
}

# The end message for each ending. Each key is an ending path.

ENDINGS = {
    "ending_ambush": (
        "ENDING: Ambushed!\n"
        "After following the tracks, you find your prey, but you also run "
        "into a much larger, more equipped hunting party. They immediately "
        "begin attacking your party, and due to your party's smaller size "
        "and unpreparedness, the other party takes your supplies, your "
        "prey, and your life."
    ),
    "ending_warning": (
        "ENDING: The Village Moves On\n"
        "Following your group member back, you reach the vantage point and "
        "see another group in front of yours following the tracks to a "
        "clearing with prey. You and your friend decide to head back to "
        "the festival to warn the others. Everyone clears out, but they "
        "leave many supplies behind, forcing the village to start anew "
        "somewhere else."
    ),
    "ending_concoction": (
        "ENDING: The Shaman's Cup\n"
        "You accept the shaman's proposition, drinking deep from his cup. "
        "It hits you instantly, every sense is dialed to eleven. The music "
        "becomes a cacophony of sounds. Despite being far enough from the "
        "fire to not feel its heat, your body begins to burn, and the "
        "light from the fire hurts your eyes. Everything goes black, and "
        "when you awake, no one from your village is left. All of the "
        "supplies, the food, the people are gone, and you're left "
        "wondering what the shaman put in that cup."
    ),
    "ending_imposters": (
        "ENDING: Strangers in the Village\n"
        "You refuse the shaman's offer, and shortly after the ritual ends, "
        "the hunting party arrives. Something is off, and as the cheers "
        "turn into screams, you make two realizations: 1. More people are "
        "coming back than people that left. 2. This hunting party is not "
        "from your village. You manage to find a horse, and ride away as "
        "fast as you can, leaving with your life, but nothing else."
    ),
    "ending_valve_fixed": (
        "ENDING: Humanity Reaches Mars\n"
        "You twist the valve and it doesn't budge. You put all your "
        "strength into trying to twist the valve into the correct "
        "position, and the valve moves just enough. You take your seat and "
        "land on Mars safely. You and your crew inhabit Mars and expand "
        "humanity's reach on the galaxy."
    ),
    "ending_valve_ignored": (
        "ENDING: The Forgotten Valve\n"
        "You tell the board engineer that the valve is misaligned. He says "
        "he'll get to it after checking something else. When the shuttle "
        "makes it into space, everyone begins to choke. The engineer "
        "forgot to tighten the valve, and your vision fades to black."
    ),
    "ending_bad_notes": (
        "ENDING: Unreadable Handwriting\n"
        "You take over 2 hours worth of notes, and when the time comes to "
        "use them to build a habitat, you realize you can't read part of "
        "your own handwriting. You try your best, but can't put the pieces "
        "together correctly. The habitat is flimsy, and a storm rips "
        "through it, leaving your crew stranded."
    ),
    "ending_good_memory": (
        "ENDING: A Home Among the Stars\n"
        "After landing, you perfectly remember how the pieces fit, and you "
        "and your team assemble it in a few hours. With all systems "
        "operational, you and your crew live out the rest of your days on "
        "Mars' surface, ensuring humanity's future among the stars."
    ),
}

START_PATH = "intro"  # the first scene of the game
LINE_WIDTH = 70       # how wide printed story text is

# History of the paths the player has visited in this game.
choices = []


# ---------- Functions ----------

def get_name():
    """Prompts for and returns the input name."""
    # Keep asking until the player types something other than blank spaces
    while True:
        name = input("What is your name? ").strip()
        if name:
            return name
        print("Your name cannot be empty. Please try again.")


def print_welcome(name):
    """Prints the welcome message and rules."""
    print()
    print(f"Welcome to Lost In Time, {name}!")
    print("Rules:")
    print("  - Make choices to navigate through the story.")
    print("  - Type the number of the choice you want, then press Enter.")
    print("  - Type B to go back to your previous choice.")
    print("  - Type R to restart the game from the beginning.")
    print("  - There are 8 different endings. Can you find them all?")


def get_story(path):
    """Returns the story text for the current path."""
    # Look up the path in the story dictionary (with a safe default)
    return STORY.get(path, "You are lost in time. (Missing story text.)")


def get_choices(path):
    """Returns the available choices for the current path."""
    # Look up the path in the choices dictionary (empty if not found)
    return CHOICES.get(path, {})


def start_game():
    """Initializes the game and presents the first choice."""
    # Reset the game state so the history only contains the first scene
    choices.clear()
    choices.append(START_PATH)
    print()
    input("Press Enter to start the game...")
    # Show the first scene and return the path the player picks
    return make_choice(START_PATH)


def make_choice(path):
    """Presents the choices for the current path, updates the game state,
    and returns the next path."""
    # Show the story text for this scene
    print()
    print(textwrap.fill(get_story(path), LINE_WIDTH))
    print()

    # Show the numbered choices
    options = list(get_choices(path).items())
    for number, (text, next_path) in enumerate(options, start=1):
        print(f"{number}. {text}")
    print("(Type B to go back or R to restart.)")

    # Keep asking until the player gives a valid answer
    while True:
        answer = input("Enter your choice: ").strip().upper()

        # Go back to the previous choice
        if answer == "B":
            if len(choices) > 1:
                choices.pop()  # remove the current scene from the history
                print("\nYou go back to your previous choice.")
                return choices[-1]
            print("There is nothing to go back to yet.")
            continue

        # Restart the game from the first scene
        if answer == "R":
            choices.clear()
            choices.append(START_PATH)
            print("\nRestarting the game...")
            return START_PATH

        # Otherwise the answer must be a number (catch non-numbers)
        try:
            number = int(answer)
        except ValueError:
            print("That is not a number. Please enter a number, B, or R.")
            continue

        # Make sure the number matches one of the choices
        if 1 <= number <= len(options):
            next_path = options[number - 1][1]
            choices.append(next_path)  # track the player's decision
            return next_path
        print(f"Please enter a number from 1 to {len(options)}.")


def play_again():
    """Prompts for and returns 'Y' if the player chooses to play again."""
    # Keep asking until the player answers Y or N
    while True:
        answer = input("Would you like to play again? (Y/N): ").strip().upper()
        if answer in ("Y", "YES"):
            return "Y"
        if answer in ("N", "NO"):
            return "N"
        print("Please enter Y or N.")


def print_end_message(name, ending):
    """Prints the end message based on the ending achieved."""
    # Show the ending text, then a short summary for the player
    print()
    print("=" * LINE_WIDTH)
    for line in ENDINGS.get(ending, "THE END").split("\n"):
        print(textwrap.fill(line, LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print(f"Well played, {name}! I hope you enjoyed!")
    print()


# ---------- Main program ----------

def main():
    # Get the user's name
    name = get_name()
    # Print the welcome message and rules
    print_welcome(name)
    # Main game loop
    while True:
        # Start the game and get the first path
        current_path = start_game()
        # Keep making choices until the player reaches an ending
        while current_path not in ENDINGS:
            current_path = make_choice(current_path)
        # Print the end message
        ending = current_path
        print_end_message(name, ending)
        # Check if the user wants to play again
        replay = play_again()
        if replay != "Y":
            break
    # Thank the player and end the program
    print(f"\nThank you for playing, {name}!")


if __name__ == "__main__":
    main()