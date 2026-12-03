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


def write_students_information(students: list[Student]) -> int:
    with open("students.pickle", "wb") as f:
        for student in students:
            pickle.dump(student, f)
    return len(students)


def write_groups_information(groups: list[Group]) -> int:
    with open("groups.pickle", "wb") as f:
        sizes = []
        for group in groups:
            pickle.dump(group, f)
            sizes.append(len(group.students))
    return max(sizes, default=0)


def read_students_information() -> list[Student]:
    students = []
    with open("students.pickle", "rb") as f:
        while True:
            try:
                students.append(pickle.load(f))
            except EOFError:
                break
    return students


def read_groups_information() -> set[str]:
    groups = []
    with open("groups.pickle", "rb") as f:
        while True:
            try:
                groups.append(pickle.load(f))
            except EOFError:
                break
    names = set()
    for group in groups:
        names.add(group.specialty.name)
    return names
