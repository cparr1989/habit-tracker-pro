habits = {}

def add_habit():
    name = input("Habit name: ")

    habits[name] = {
        "completed": 0,
        "missed": 0,
        "streak": 0,
        "best_streak": 0
    }

    print("Habit added.")

def log_habit():
    name = input("Habit name: ")

    if name not in habits:
        print("Habit not found.")
        return

    completed = input("Completed today? (yes/no): ").lower()

    if completed == "yes":
        habits[name]["completed"] += 1
        habits[name]["streak"] += 1

        if habits[name]["streak"] > habits[name]["best_streak"]:
            habits[name]["best_streak"] = habits[name]["streak"]

    else:
        habits[name]["missed"] += 1
        habits[name]["streak"] = 0

def view_dashboard():

    print("\nHabit Dashboard")
    print("----------------")

    for habit, data in habits.items():

        total = data["completed"] + data["missed"]

        if total > 0:
            completion_rate = (data["completed"] / total) * 100
        else:
            completion_rate = 0

        print(f"\nHabit: {habit}")
        print(f"Completed: {data['completed']}")
        print(f"Missed: {data['missed']}")
        print(f"Current Streak: {data['streak']}")
        print(f"Best Streak: {data['best_streak']}")
        print(f"Completion Rate: {completion_rate:.2f}%")

def view_summary():

    total_habits = len(habits)

    print("\nSummary")
    print("--------")
    print(f"Total Habits: {total_habits}")

    for habit, data in habits.items():
        print(f"{habit}: {data['streak']} day streak")

while True:

    print("\nHabit Tracker Pro")
    print("1. Add Habit")
    print("2. Log Habit")
    print("3. View Dashboard")
    print("4. View Summary")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_habit()

    elif choice == "2":
        log_habit()

    elif choice == "3":
        view_dashboard()

    elif choice == "4":
        view_summary()

    elif choice == "5":
        break

    else:
        print("Invalid choice.")
