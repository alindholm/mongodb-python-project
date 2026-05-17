from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")

db = client["school_grades"]


def list_courses():
    courses = db.courses.find()

    for course in courses:
        print(course)


def add_course():
    name = input("Course name: ")
    teacher_name = input("Teacher name: ")
    credits = int(input("Credits: "))
    year = int(input("Year: "))
    semester = input("Semester: ")
    topics = input("Topics separated by comma: ").split(",")

    course = {
        "name": name,
        "teacher_name": teacher_name,
        "credits": credits,
        "year": year,
        "semester": semester,
        "topics": topics
    }

    db.courses.insert_one(course)
    print("Course added")


def update_course():
    course_id = input("Course id: ")
    new_name = input("New course name: ")

    db.courses.update_one(
        {"_id": ObjectId(course_id)},
        {"$set": {"name": new_name}}
    )

    print("Course updated")


def delete_course():
    course_id = input("Course id: ")

    db.courses.delete_one({"_id": ObjectId(course_id)})

    print("Course deleted")


def list_grades():
    grades = db.grades.find()

    for grade in grades:
        print(grade)


def add_grade():
    course_id = input("Course id: ")
    student_name = input("Student name: ")
    student_number = input("Student number: ")
    grade_value = int(input("Grade: "))
    comment = input("Comment: ")

    grade = {
        "course_id": ObjectId(course_id),
        "student_name": student_name,
        "student_number": student_number,
        "grade": grade_value,
        "comment": comment,
        "passed": grade_value > 0
    }

    db.grades.insert_one(grade)
    print("Grade added")


def update_grade():
    grade_id = input("Grade id: ")
    new_grade = int(input("New grade: "))

    db.grades.update_one(
        {"_id": ObjectId(grade_id)},
        {
            "$set": {
                "grade": new_grade,
                "passed": new_grade > 0
            }
        }
    )

    print("Grade updated")


def delete_grade():
    grade_id = input("Grade id: ")

    db.grades.delete_one({"_id": ObjectId(grade_id)})

    print("Grade deleted")


while True:
    print()
    print("1. List courses")
    print("2. Add course")
    print("3. Update course")
    print("4. Delete course")
    print("5. List grades")
    print("6. Add grade")
    print("7. Update grade")
    print("8. Delete grade")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        list_courses()
    elif choice == "2":
        add_course()
    elif choice == "3":
        update_course()
    elif choice == "4":
        delete_course()
    elif choice == "5":
        list_grades()
    elif choice == "6":
        add_grade()
    elif choice == "7":
        update_grade()
    elif choice == "8":
        delete_grade()
    elif choice == "0":
        break