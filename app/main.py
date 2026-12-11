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


def write_groups_information(group_list: list[Group]) -> int:
    max_students = 0
    with open("groups.pickle", "wb") as file:
        for group in group_list:
            total_students = len(group.students)
            if total_students > max_students:
                max_students = total_students
            pickle.dump(group, file)
    return max_students


def write_students_information(student_list: list[Student]) -> int:
    with open("students.pickle", "wb") as file:
        for student in student_list:
            pickle.dump(student, file)
    return len(student_list)


def read_students_information() -> list:
    students = []
    with open("students.pickle", "rb") as file:
        while True:
            try:
                student = pickle.load(file)
                students.append(student)
            except EOFError:
                break
    return students


def read_groups_information() -> list:
    groups = []
    specialty_list = []
    with open("groups.pickle", "rb") as file:
        while True:
            try:
                groups = pickle.load(file)
                specialty_list.append(groups.specialty.name)
            except EOFError:
                break
    return list(set(specialty_list))
