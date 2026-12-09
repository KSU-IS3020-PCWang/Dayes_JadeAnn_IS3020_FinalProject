# IS 3020 Final Project

## Student and Project Information

- **Student name:** Jade-Ann Dayes
- **GitHub username:** JadeAnnDayes
- **Project title:** Student Assignment Tracker
- **Application purpose:** This application helps students organize assignments, track due dates, manage priorities, and keep up with completed and incomplete work.

## How to Run the Application

This application requires Python 3.10 or newer.

Required files:
- `main.py`
- `data/assignments.csv`

To run the application in PyCharm:

1. Download or clone the project from GitHub.
2. Open the project folder in PyCharm.
3. Configure a Python interpreter.
4. Make sure the `data` folder is included.
5. Open `main.py`.
6. Click the green Run button.
7. Follow the menu options displayed in the terminal.

## Major Features

- Add assignments with course name, description, due date, and priority.
- View all assignments.
- View upcoming and overdue assignments.
- Search assignments by course.
- Mark assignments as complete.
- Edit existing assignments.
- Delete assignments.
- Count incomplete assignments by course.
- Save and load assignment information using CSV files.

## Python Concepts Used

**Functions:** The application uses functions to separate different tasks, such as adding, editing, deleting, and displaying assignments.

**Collections:** Lists and dictionaries are used to store and organize assignment information.

**Conditionals:** If and elif statements are used to process menu choices and determine assignment status.

**Loops:** While loops keep the menu running, and for loops process assignments.

**File Persistence:** CSV files allow assignment information to be saved and loaded when the application is restarted.

**Exception Handling:** The program checks date formats and handles invalid date input so incorrect dates are not accepted.

## Data Files

### assignments.csv

This file stores assignment information.

Fields include:
- `id` – Unique assignment identifier.
- `course` – Course associated with the assignment.
- `description` – Assignment name or details.
- `due_date` – Assignment deadline in YYYY-MM-DD format.
- `priority` – Assignment importance level.
- `status` – Whether the assignment is complete or incomplete.

## Testing Summary

The application should be tested using the following scenarios:

- Adding a new assignment with valid information.
- Entering an invalid date format.
- Viewing all saved assignments.
- Searching for assignments by course.
- Marking an assignment complete.
- Editing assignment details.
- Deleting an assignment.
- Checking overdue assignments.
- Counting incomplete assignments by course.
- Saving assignments and reopening the application to confirm the information remains available.
- Checking application behavior when the CSV file is missing or empty.

## AI Use

ChatGPT was used as an AI support tool to help review code, suggest improvements, and assist with organizing the application. I reviewed the suggestions and used them to improve features such as assignment editing, deleting, overdue date checking, and CSV file handling.

I also focused on keeping the code understandable and appropriate for my current Python knowledge. I reviewed the application and tested its features to improve my understanding of how the functions and file handling work together.

Complete `AI_USAGE.md` and summarize the most important AI-assisted improvements here.

AI helped improve the program by adding assignment editing and deleting, overdue date tracking, sorting by due date, counting incomplete assignments by course, and improving CSV saving and loading. The code was also simplified to make it easier to understand and maintain.

Project setup checkpoint 
