import dataclasses
from datetime import datetime
import pickle


@dataclasses.dataclass
class Specialty:
    name: str
    number: int


@dataclasses.dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: datetime
    average_mark: float
    has_scholarship: bool
    phone_number: str
    address: str


@dataclasses.dataclass
class Group:
    specialty: Specialty
    course: int
    students: list[Student]


def write_students_information(students: list) -> int:
    with open("students.pickle", "wb") as students_file:
        for student in students:
            pickle.dump(student, students_file)
    return len(students)


def read_students_information() -> list:
    students = []

    with open("students.pickle", "rb") as students_file:
        while True:
            try:
                students.append(pickle.load(students_file))
            except EOFError:
                break
    return students


def write_groups_information(groups: list) -> int:
    with open("groups.pickle", "wb") as groups_file:
        max_students = 0

        for group in groups:
            pickle.dump(group, groups_file)
            students_count = len(group.students)
            if students_count > max_students:
                max_students = students_count
    return max_students


def read_groups_information() -> list:
    specialty_names = []

    with open("groups.pickle", "rb") as groups_file:
        while True:
            try:
                group = pickle.load(groups_file)
            except EOFError:
                break
            if group.specialty.name not in specialty_names:
                specialty_names.append(group.specialty.name)
    return specialty_names
