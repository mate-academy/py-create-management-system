from dataclasses import dataclass
from datetime import datetime
import pickle


@dataclass
class Specialty:
    name: str
    number: int


@dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: datetime
    average_mark: float
    has_scholarship: bool
    phone_number: str
    address: str


@dataclass
class Group:
    specialty: Specialty
    course: int
    students: list[Student]


def write_groups_information(groups: list[Group]) -> int:
    maximum_nr_of_students = 0
    with open("groups.pickle", "wb") as groups_file:
        for group in groups:
            pickle.dump(group, groups_file)
            if len(group.students) > maximum_nr_of_students:
                maximum_nr_of_students = len(group.students)
    return maximum_nr_of_students


def write_students_information(students: list[Student]) -> int:
    with open("students.pickle", "wb") as students_file:
        for student in students:
            pickle.dump(student, students_file)
    return len(students)


def read_groups_information() -> list[str]:
    specialties = []
    with open("groups.pickle", "rb") as groups_file:
        while True:
            try:
                group = pickle.load(groups_file)
                specialties.append(group.specialty.name)
            except EOFError:
                specialties = list(set(specialties))
                break
    return specialties


def read_students_information() -> list[Student]:
    students = []
    with open("students.pickle", "rb") as students_file:
        while True:
            try:
                student = pickle.load(students_file)
                students.append(student)
            except EOFError:
                break
    return students
