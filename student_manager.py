"""Simple CSV-backed Student Record Management System."""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.csv")
FIELDS = ["student_id", "name", "age", "course"]


def load_students():
    """Return all saved students; create an empty CSV file when needed."""
    if not DATA_FILE.exists():
        save_students([])
        return []
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print(f"Could not read student data: {error}")
        return []


def save_students(students):
    """Write student records to CSV."""
    try:
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(students)
    except (OSError, csv.Error) as error:
        print(f"Could not save student data: {error}")


def add_student(students, student_id, name, age, course):
    """Add one student; return True when successful."""
    if any(student["student_id"] == student_id for student in students):
        print("That student ID already exists.")
        return False
    students.append({"student_id": student_id, "name": name,
                     "age": str(age), "course": course})
    save_students(students)
    return True


def find_student(students, student_id):
    """Find and return one student, or None."""
    return next((s for s in students if s["student_id"] == student_id), None)


def list_students(students):
    """Print all students."""
    if not students:
        print("No student records yet.")
        return
    for student in students:
        print(" | ".join(student[field] for field in FIELDS))


def update_student(students, student_id, name, age, course):
    student = find_student(students, student_id)
    if student is None:
        return False
    student.update(name=name, age=str(age), course=course)
    save_students(students)
    return True


def delete_student(students, student_id):
    student = find_student(students, student_id)
    if student is None:
        return False
    students.remove(student)
    save_students(students)
    return True


def ask_age():
    """Keep asking until a positive whole-number age is entered."""
    while True:
        try:
            age = int(input("Age: "))
            if age <= 0:
                raise ValueError("Age must be greater than zero")
            return age
        except ValueError as error:
            print(f"Please enter a valid positive number. ({error})")


def main():
    students = load_students()
    actions = {"1": "Add", "2": "View", "3": "Update", "4": "Delete", "5": "Exit"}
    while True:
        print("\nStudent Records")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose 1-5: ").strip()
        try:
            if choice == "1":
                student_id = input("Student ID: ").strip()
                name = input("Name: ").strip()
                course = input("Course: ").strip()
                if not all((student_id, name, course)):
                    raise ValueError("ID, name, and course cannot be empty")
                print("Student added." if add_student(students, student_id, name, ask_age(), course)
                      else "Student was not added.")
            elif choice == "2":
                list_students(students)
            elif choice == "3":
                student_id = input("Student ID to update: ").strip()
                name = input("New name: ").strip()
                course = input("New course: ").strip()
                if not all((name, course)):
                    raise ValueError("Name and course cannot be empty")
                print("Updated." if update_student(students, student_id, name, ask_age(), course)
                      else "Student ID not found.")
            elif choice == "4":
                student_id = input("Student ID to delete: ").strip()
                print("Deleted." if delete_student(students, student_id) else "Student ID not found.")
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Choose a number from 1 to 5.")
        except ValueError as error:
            print(f"Input problem: {error}")
        finally:
            # This block runs after every menu action, including input errors.
            pass


if __name__ == "__main__":
    main()
