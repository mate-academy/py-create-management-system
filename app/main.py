import dataclasses
import pickle
from datetime import datetime
from typing import Any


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
    students: list[Student] = dataclasses.field(default_factory=list)


def _write_objects(file_name: str, objects: list) -> None:
    with open(file_name, "wb") as pickle_file:
        for item in objects:
            pickle.dump(item, pickle_file)


def _read_objects(file_name: str) -> list[Any]:
    objects = []
    with open(file_name, "rb") as pickle_file:
        while True:
            try:
                objects.append(pickle.load(pickle_file))
            except EOFError:
                break
    return objects


def write_groups_information(groups: list[Group]) -> int:
    _write_objects("groups.pickle", groups)
    return max((len(group.students) for group in groups), default=0)


def write_students_information(students: list[Student]) -> int:
    _write_objects("students.pickle", students)
    return len(students)


def read_groups_information() -> list[str]:
    specialty_names = []
    for group in _read_objects("groups.pickle"):
        if group.specialty.name not in specialty_names:
            specialty_names.append(group.specialty.name)
    return specialty_names


def read_students_information() -> list[Student]:
    return _read_objects("students.pickle")
