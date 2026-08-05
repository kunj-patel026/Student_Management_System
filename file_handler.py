import csv
import os

FILE_NAME = "students.csv"


def load_students():
    students = []

    if not os.path.exists(FILE_NAME):
        return students

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append(row)

    return students


def save_students(students):

    with open(FILE_NAME, mode="w", newline="") as file:

        fieldnames = ["id", "name", "age", "course"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(students)