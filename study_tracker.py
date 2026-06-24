from datetime import datetime

sessions = []

def add_session():
    """Add a new study session."""
    course = input("Course: ").strip()

    try:
        minutes = int(input("Minutes Studied: "))
    except ValueError:
        print("Please enter a valid number of minutes.")
        return

    session = {
        "course": course,
        "minutes": minutes,
        "date": datetime.now().strftime("%Y-%m-%d"), # Date in YYYY-MM-DD format
    }

    sessions.append(session)
    print("Study session added.\n")

def view_sessions():
    """View all recorded study sessions."""
    if not sessions:
        print("No study sessions recorded.\n")
        return

    print("\nStudy Sessions:")
    
    for i, session in enumerate(sessions, start=1): # No zero indexing for user-friendliness
        print(
            f"{i}. {session['course']} | "
            f"{session['minutes']} minutes | "
            f"{session['date']}"
        )

    print()

def total_study_time():
    """Calculate and display total study time."""
    total = sum(session["minutes"] for session in sessions)

    print(f"\nTotal study time: {total} minutes\n")
    
def search_course():
    """Search for sessions by course name."""
    keyword = input("Enter course name: ").strip().lower()

    matches = []

    for session in sessions:
        if keyword in session["course"].lower():
            matches.append(session)

    if not matches:
        print("No matching sessions found.\n")
        return

    print("\nMatching Sessions:")

    for session in matches:
        print(
            f"{session['course']} | "
            f"{session['minutes']} minutes | "
            f"{session['date']}"
        )

    print()
    
def course_statistics():
    """Display statistics for each course."""
    if not sessions:
        print("No study sessions recorded.\n")
        return

    totals = {}

    for session in sessions:
        course = session["course"]

        if course not in totals:
            totals[course] = 0

        totals[course] += session["minutes"]

    print("\nStudy Time by Course:")

    for course, minutes in totals.items():
        print(f"{course}: {minutes} minutes")

    print()
    
def average_study_time():
    """Calculate and display average study time per session."""
    if not sessions:
        print("No study sessions recorded.\n")
        return

    total_minutes = sum(session["minutes"] for session in sessions)
    average = total_minutes / len(sessions)

    print(f"\nAverage session length: {average:.1f} minutes\n")

def sort_sessions():
    """Sort and display sessions by duration."""
    if not sessions:
        print("No study sessions recorded.\n")
        return

    sorted_sessions = sorted(
        sessions,
        key=lambda session: session["minutes"],
        reverse=True
    )

    print("\nSessions (Longest First):")

    for session in sorted_sessions:
        print(
            f"{session['course']} | "
            f"{session['minutes']} minutes | "
            f"{session['date']}"
        )

    print()

def main():
    """Main program loop."""
    while True:
        print("=== Study Session Tracker ===")
        print("1. Add Study Session")
        print("2. View Sessions")
        print("3. View Total Study Time")
        print("4. Search by Course")
        print("5. View Course Statistics")
        print("6. View Average Study Time")
        print("7. Sort Sessions by Duration")
        print("8. Quit")

        choice = input("Choose an option: ").strip()

        # Handle user choice - call the relevant functions
        if choice == "1": add_session()
        elif choice == "2": view_sessions()
        elif choice == "3": total_study_time()
        elif choice == "4": search_course()
        elif choice == "5": course_statistics()
        elif choice == "6": average_study_time()
        elif choice == "7": sort_sessions()
        elif choice == "8": 
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()