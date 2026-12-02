import dataclasses
import datetime
import pickle


@dataclasses.dataclass
class Specialty:
    name: str
    number: int


@dataclasses.dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: datetime.date
    average_mark: float
    has_scholarship: bool
    phone_number: str
    address: str


@dataclasses.dataclass
class Group:
    specialty: Specialty
    course: int
    students: list[Student]


def write_groups_information(groups: list[Group]) -> int:
    with open("groups.pickle", "wb") as groups_file:
        for group in groups:
            pickle.dump(group, groups_file)

    return max([len(group.students) for group in groups], default=0)


def write_students_information(students: list[Student]) -> int:
    with open("students.pickle", "wb") as students_file:
        for student in students:
            pickle.dump(student, students_file)

    return len(students)


def read_groups_information() -> list[str]:
    groups = []

    with (open("groups.pickle", "rb")) as groups_pickle:
        while True:
            try:
                groups.append(pickle.load(groups_pickle))
            except EOFError:
                break

    specialties = [group.specialty.name for group in groups]

    return list(set(specialties))


def read_students_information() -> list[Student]:
    students = []

    with (open("students.pickle", "rb")) as students_pickle:
        while True:
            try:
                students.append(pickle.load(students_pickle))
            except EOFError:
                break

    return students
