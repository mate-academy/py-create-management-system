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
    result = max([len(group.students) for group in groups], default=0)

    with open("groups.pickle", "wb") as file:
        pickle.dump(groups, file)

    return result


def write_students_information(students: list[Student]) -> int:
    result = len(students)

    with open("students.pickle", "wb") as file:
        pickle.dump(students, file)

    return result


def read_groups_information() -> list:
    with open("groups.pickle", "rb") as file:
        data = pickle.load(file)

    specialties = set()

    for group in data:
        specialties.add(group.specialty.name)

    result = list(specialties)

    return result


def read_students_information() -> list:
    with open("students.pickle", "rb") as file:
        data = pickle.load(file)

    return data
