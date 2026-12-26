import dataclasses
import pickle
from datetime import date


@dataclasses.dataclass
class Specialty:
    name: str
    number: int


@dataclasses.dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: date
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
    max_students_in_group = 0
    with open("groups.pickle", "wb") as file:
        pickle.dump(group_list, file)
        for group in group_list:
            max_students_in_group = (
                max(max_students_in_group, len(group.students))
            )
    return max_students_in_group


def write_students_information(student_list: list[Student]) -> int:
    with open("students.pickle", "wb") as file:
        pickle.dump(student_list, file)
    return len(student_list)


def read_groups_information() -> list[str]:
    try:
        with open("groups.pickle", "rb") as file:
            group_list = pickle.load(file)
    except EOFError:
        return []
    return list(dict.fromkeys(group.specialty.name for group in group_list))


def read_students_information() -> list[Student]:
    with open("students.pickle", "rb") as file:
        return pickle.load(file)
