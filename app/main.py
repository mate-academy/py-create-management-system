import pickle
from dataclasses import dataclass
from datetime import datetime

GROUPS_FILE_NAME = "groups.pickle"
STUDENTS_FILE_NAME = "students.pickle"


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


def write_instances(file_name: str, instances: list) -> None:
    with open(file_name, "wb") as pickle_file:
        for instance in instances:
            pickle.dump(instance, pickle_file)


def read_instances(file_name: str) -> list:
    instances = []
    with open(file_name, "rb") as pickle_file:
        while True:
            try:
                instances.append(pickle.load(pickle_file))
            except EOFError:
                break
    return instances


def write_groups_information(groups: list[Group]) -> int:
    write_instances(GROUPS_FILE_NAME, groups)
    return max((len(group.students) for group in groups), default=0)


def write_students_information(students: list[Student]) -> int:
    write_instances(STUDENTS_FILE_NAME, students)
    return len(students)


def read_groups_information() -> set[str]:
    return {
        group.specialty.name for group in read_instances(GROUPS_FILE_NAME)
    }


def read_students_information() -> list[Student]:
    return read_instances(STUDENTS_FILE_NAME)
