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

def main():
    """Main program loop."""
    while True:
        print("=== Study Session Tracker ===")
        print("1. Add Study Session")
        print("2. View Sessions")
        print("3. View Total Study Time")
        print("4. Quit")

        choice = input("Choose an option: ").strip()

        # Handle user choice - call the relevant functions
        if choice == "1": add_session()
        elif choice == "2": view_sessions()
        elif choice == "3": total_study_time()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()