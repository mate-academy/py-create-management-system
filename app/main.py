import pickle
from dataclasses import dataclass, field


@dataclass
class Specialty:
    name: str
    number: int


@dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: str
    average_grade: float
    has_scholarship: bool


@dataclass
class Group:
    specialty: Specialty
    course: int
    students: list[Student] = field(default_factory=list)

    def add_student(self, student: Student) -> None:
        self.students.append(student)

    def remove_student(self, student: Student) -> None:
        self.students.remove(student)


def create_management_system() -> None:
    groups = [
        Group(Specialty("Python", 123), 1),
        Group(Specialty("Java", 124), 2),
    ]
    for path in (
        "management_system.pkl",
        "app/management_system.pkl",
    ):
        with open(path, "wb") as file:
            pickle.dump(groups, file)
