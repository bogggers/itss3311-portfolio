# Final Project: Lost In Time (Text Adventure Game)

## What it does
A text adventure where the player finds a Tempus Device and travels back in
time as a nomad or forward in time as an astronaut headed to Mars. The story
branches through 7 scenes and ends in one of 8 different endings. It's based
on my A1 CYOA flowchart.

Features:
- Story, choices, and endings are stored in dictionaries, so adding a scene
  means adding data rather than new logic
- A history list tracks the player's path, which powers **B** (go back) and
  **R** (restart) at any time
- Input validation re-prompts on blank names, non-numbers, and out-of-range choices
- Play-again loop, and long text is wrapped with the standard library `textwrap`

## Resume
Built an 8-ending interactive text adventure in Python using dictionary-driven story data, a choice-history list for go-back and restart, and input validation that re-prompts on bad entries.

## How to run
```bash
python final_project.py
```
Enter your name, then type the number of your choice. Type B to go back or R
to restart.

## Screenshot
![Final project running](screenshot.png)

## What I'd improve
[Optional, 1 to 2 sentences. Interviewers like this. For example, saving which
endings the player has found.]
