# Study Session Tracker

A simple command-line application for recording and reviewing study sessions.

## Overview

Study Session Tracker allows users to log the time they spend studying different courses and view basic summaries of their study habits, including search, statistics, and sorting features. The goal is to provide a lightweight way to keep track of study time without requiring external tools or accounts.

This project was created as a small Python exercise focused on working with lists, dictionaries, functions, user input, and basic program organization.

## Features

* Add a study session
* Record course name and minutes studied
* View all recorded study sessions
* Calculate total study time
* Search sessions by course
* View cumulative study time by course
* Calculate average study session length
* Sort sessions by duration
* Menu-driven command-line interface

## Technologies

* Python 3
* Standard Library (`datetime`)

## Running the Program

1. Clone the repository.
2. Navigate to the project directory.
3. Run:

```bash
python study_tracker.py
```

## Example Menu

```text
=== Study Session Tracker ===
1. Add Study Session
2. View Sessions
3. View Total Study Time
4. Search by Course
5. Course Statistics
6. Average Session Length
7. Sort Sessions by Length
8. Quit
```

## Design Decisions

### Dictionary-Based Storage

Each study session is stored as a dictionary containing the course name, study duration, and date. This keeps the data structure simple while remaining easy to extend.

### Separate Functions

Each menu action is implemented as its own function. This improves readability and makes individual features easier to modify and test.

### In-Memory Data

The application currently stores data only while the program is running. This keeps the implementation lightweight and focused on core functionality.

## Future Improvements

Potential future enhancements include:

* Save sessions to a file
* Import/export study history
* Study streak calculations
* Date-range filtering
* Graphical visualizations
* Goal-setting features

## Project Structure

```text
study_tracker.py    # Main application logic
README.md           # Project documentation
```