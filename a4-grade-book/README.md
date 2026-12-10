# A4: Student Grade Book Lookup

## What it does
Looks up a student by name in a dictionary of quiz scores. If the student
exists, it prints their scores, average, highest score, how many scores are
above average, and a sorted copy of the scores. If not, it offers to add them
by parsing comma-separated text (like `70,85,90`) into a list of integers,
then reports the same stats.

## Resume
Built a Python grade book lookup using dictionaries that retrieves a student's record or creates one from comma-separated input, then reports average, highest score, and above-average count.

## How to run
```bash
python grade_book_lookup.py
```
Pre-loaded students: david, james, anebelle. Type `done` to quit.

## Screenshot
![A4 running](screenshot.png)

## Discussion
An upsert is a database operation that combines inserting and updating records. If a record does not exist, it creates a new one, but if it already exists, it updates the existing information. Databases use upserts because they simplify code, save time, and eliminate the need for separate steps to check whether a record already exists.
