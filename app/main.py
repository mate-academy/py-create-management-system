import pickle
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from typing import Any

GROUPS_FILE = "groups.pickle"
STUDENTS_FILE = "students.pickle"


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


def _write_instances(file_name: str, instances: list[Any]) -> None:
    with open(file_name, "wb") as pickle_file:
        for instance in instances:
            pickle.dump(instance, pickle_file)


def _read_instances(file_name: str) -> Iterator[Any]:
    with open(file_name, "rb") as pickle_file:
        while True:
            try:
                yield pickle.load(pickle_file)
            except EOFError:
                return


def write_groups_information(groups: list[Group]) -> int:
    _write_instances(GROUPS_FILE, groups)
    return max((len(group.students) for group in groups), default=0)


def write_students_information(students: list[Student]) -> int:
    _write_instances(STUDENTS_FILE, students)
    return len(students)


def read_groups_information() -> list[str]:
    names = (group.specialty.name for group in _read_instances(GROUPS_FILE))
    return list(dict.fromkeys(names))


def read_students_information() -> list[Student]:
    return list(_read_instances(STUDENTS_FILE))
