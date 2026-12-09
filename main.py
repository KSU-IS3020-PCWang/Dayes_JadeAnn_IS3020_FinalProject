import csv
from datetime import datetime
from pathlib import Path

FILE_NAME = Path("data/assignments.csv")
FIELDS = ["id", "course", "description", "due_date", "priority", "status"]


def load_assignments():
    assignments = []
    if FILE_NAME.exists():
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                assignments.append(row)
    return assignments


def save_assignments(assignments):
    FILE_NAME.parent.mkdir(exist_ok=True)
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(assignments)


def add_assignment(assignments):
    course = input("Course name: ").strip()
    description = input("Assignment description: ").strip()
    due_date = input("Due date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Please enter the date in YYYY-MM-DD format.")
        return

    priority = input("Priority (Low, Medium, High): ").strip().title()
    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    assignment = {
        "id": str(len(assignments) + 1),
        "course": course,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "status": "Incomplete"
    }

    assignments.append(assignment)
    save_assignments(assignments)
    print("Assignment added.")


def view_assignments(assignments):
    if not assignments:
        print("There are no assignments yet.")
        return

    for item in assignments:
        print(item["id"], "-", item["course"], "-", item["description"],
              "| Due:", item["due_date"], "|", item["priority"],
              "|", item["status"])


def view_upcoming(assignments):
    incomplete = [item for item in assignments if item["status"] == "Incomplete"]
    incomplete.sort(key=lambda item: item["due_date"])

    if not incomplete:
        print("No incomplete assignments.")
        return

    for item in incomplete:
        print(item["course"], "-", item["description"],
              "| Due:", item["due_date"])


def mark_complete(assignments):
    assignment_id = input("Enter assignment ID to mark complete: ").strip()

    for item in assignments:
        if item["id"] == assignment_id:
            item["status"] = "Complete"
            save_assignments(assignments)
            print("Assignment marked complete.")
            return

    print("Assignment ID not found.")


def main():
    assignments = load_assignments()

    while True:
        print("\nStudent Assignment Tracker")
        print("1. Add assignment")
        print("2. View all assignments")
        print("3. View upcoming assignments")
        print("4. Mark assignment complete")
        print("5. Save and exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_assignment(assignments)
        elif choice == "2":
            view_assignments(assignments)
        elif choice == "3":
            view_upcoming(assignments)
        elif choice == "4":
            mark_complete(assignments)
        elif choice == "5":
            save_assignments(assignments)
            print("Saved. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()

