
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


def get_next_id(assignments):
    if len(assignments) == 0:
        return 1
    return max(int(item["id"]) for item in assignments) + 1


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
        "id": str(get_next_id(assignments)),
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
    today = datetime.today().date().isoformat()
    incomplete = [item for item in assignments if item["status"] == "Incomplete"]
    incomplete.sort(key=lambda item: item["due_date"])

    if not incomplete:
        print("No incomplete assignments.")
        return

    for item in incomplete:
        if item["due_date"] < today:
            label = "OVERDUE"
        else:
            label = "Upcoming"
        print(label, "-", item["course"], "-", item["description"],
              "| Due:", item["due_date"])


def search_by_course(assignments):
    course = input("Enter course to search for: ").strip().lower()
    found = False

    for item in assignments:
        if course in item["course"].lower():
            print(item["id"], "-", item["course"], "-", item["description"],
                  "| Due:", item["due_date"], "|", item["status"])
            found = True

    if not found:
        print("No assignments found for that course.")


def mark_complete(assignments):
    assignment_id = input("Enter assignment ID to mark complete: ").strip()
    for item in assignments:
        if item["id"] == assignment_id:
            item["status"] = "Complete"
            save_assignments(assignments)
            print("Assignment marked complete.")
            return
    print("Assignment ID not found.")


def edit_assignment(assignments):
    assignment_id = input("Enter assignment ID to edit: ").strip()
    for item in assignments:
        if item["id"] == assignment_id:
            new_description = input("New description (press Enter to keep current): ").strip()
            new_due_date = input("New due date YYYY-MM-DD (press Enter to keep current): ").strip()

            if new_description:
                item["description"] = new_description
            if new_due_date:
                try:
                    datetime.strptime(new_due_date, "%Y-%m-%d")
                    item["due_date"] = new_due_date
                except ValueError:
                    print("Date was not changed because the format was incorrect.")

            save_assignments(assignments)
            print("Assignment updated.")
            return
    print("Assignment ID not found.")


def delete_assignment(assignments):
    assignment_id = input("Enter assignment ID to delete: ").strip()
    for item in assignments:
        if item["id"] == assignment_id:
            confirm = input("Delete this assignment? (y/n): ").strip().lower()
            if confirm == "y":
                assignments.remove(item)
                save_assignments(assignments)
                print("Assignment deleted.")
            else:
                print("Delete cancelled.")
            return
    print("Assignment ID not found.")


def count_by_course(assignments):
    counts = {}
    for item in assignments:
        if item["status"] == "Incomplete":
            course = item["course"]
            if course in counts:
                counts[course] += 1
            else:
                counts[course] = 1

    if not counts:
        print("No incomplete assignments.")
    else:
        for course in counts:
            print(course, ":", counts[course], "incomplete assignment(s)")


def main():
    assignments = load_assignments()

    while True:
        print("\nStudent Assignment Tracker")
        print("1. Add assignment")
        print("2. View all assignments")
        print("3. View upcoming and overdue")
        print("4. Search by course")
        print("5. Mark assignment complete")
        print("6. Edit assignment")
        print("7. Delete assignment")
        print("8. Count incomplete assignments by course")
        print("9. Save and exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_assignment(assignments)
        elif choice == "2":
            view_assignments(assignments)
        elif choice == "3":
            view_upcoming(assignments)
        elif choice == "4":
            search_by_course(assignments)
        elif choice == "5":
            mark_complete(assignments)
        elif choice == "6":
            edit_assignment(assignments)
        elif choice == "7":
            delete_assignment(assignments)
        elif choice == "8":
            count_by_course(assignments)
        elif choice == "9":
            save_assignments(assignments)
            print("Saved. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 9.")


if __name__ == "__main__":
    main()
