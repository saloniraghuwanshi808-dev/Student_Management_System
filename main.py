
import json
import os

FILE_NAME = "students.json"


# Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# Manager Class
class StudentManager:

    def __init__(self):
        self.students = {}
        self.load_data()

    # Load records
    def load_data(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    data = json.load(file)

                for item in data:
                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["grade"]
                    )
                    self.students[student.student_id] = student

            except (json.JSONDecodeError, KeyError):
                print("Data file is invalid. Starting empty.")

    # Save records
    def save_data(self):
        data = [
            student.to_dict()
            for student in self.students.values()
        ]

        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    # Add student
    def add_student(self):
        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("ID cannot be empty!")
            return

        if student_id in self.students:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ").strip()
        grade = input("Enter Student Grade: ").strip()

        if not name or not grade:
            print("Name and Grade cannot be empty!")
            return

        student = Student(student_id, name, grade)
        self.students[student_id] = student

        self.save_data()
        print("Student added successfully!")

    # Update student
    def update_student(self):
        student_id = input("Enter Student ID: ").strip()

        if student_id not in self.students:
            print("Student not found!")
            return

        name = input("Enter New Name: ").strip()
        grade = input("Enter New Grade: ").strip()

        if not name or not grade:
            print("Name and Grade cannot be empty!")
            return

        self.students[student_id].name = name
        self.students[student_id].grade = grade

        self.save_data()
        print("Student updated successfully!")

    # Delete student
    def delete_student(self):
        student_id = input("Enter Student ID: ").strip()

        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # Display students
    def list_students(self):
        if not self.students:
            print("No student records found!")
            return

        print("\n----- STUDENT RECORDS -----")
        print("{:<15} {:<20} {:<10}".format(
            "ID", "NAME", "GRADE"
        ))
        print("-" * 45)

        for student in self.students.values():
            print("{:<15} {:<20} {:<10}".format(
                student.student_id,
                student.name,
                student.grade
            ))

    # Search student
    def search_student(self):
        student_id = input("Enter Student ID: ").strip()

        if student_id in self.students:
            student = self.students[student_id]

            print("\nStudent Found!")
            print("ID:", student.student_id)
            print("Name:", student.name)
            print("Grade:", student.grade)
        else:
            print("Student not found!")


# Main Program
def main():
    manager = StudentManager()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Search Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.update_student()

        elif choice == "3":
            manager.delete_student()

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            manager.search_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
