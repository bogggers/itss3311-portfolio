# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: [Bogdan Slavu]
# Date: [9/18/2026]
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

gradebook = {
    "david": [76, 95, 83, 100, 87],
    "james": [92, 87, 94, 73, 85],
    "anebelle": [75, 85, 82, 98, 34],
}
while True:
    name = input("Enter Name of Student (or type 'done' to quit): ")

    if name.lower() == "done":
          print("Have a nice day!")
          break

    if name in gradebook:
        scores = gradebook[name]
        average = sum(scores)/len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)
        print(name +":", scores)
        print("Average Score:", format(average, ".2f"))
        print("Highest Score:", highest)
        print("Scores above average:", above_count)
        print("Scores sorted highest to lowest:", sorted_scores)
    else:
        print(name, "was not found.")
        choice = input("Would you like to add this student? (Y/N): ")
        if choice.upper() =="N":
              print("Have a nice day!")
              break
        if choice.upper() == "Y":
            raw_scores = input("Enter the quiz scores seperated by commas: ")
        # The line below takes the scores the user just inputted, turns them from text into integers, separates them, and makes them useable for later calculations.
        scores = [int(score) for score in raw_scores.split(",")]
        gradebook[name] = scores
        print(name, "was added to the gradebook!")
        average = sum(scores)/len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s > average:
                            above_count = above_count + 1 
        sorted_scores = sorted(scores, reverse=True)
        print(name +":", scores)
        print("Average Score:", format(average, ".2f"))
        print("Highest Score:", highest)
        print("Scores above average:", above_count)
        print("Scores sorted highest to lowest:", sorted_scores)
        