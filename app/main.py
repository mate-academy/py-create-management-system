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
    python_specialty = Specialty("Python", 123)
    java_specialty = Specialty("Java", 124)
    python_group = Group(python_specialty, 1)
    java_group = Group(java_specialty, 2)
    with open("management_system.pkl", "wb") as file:
        pickle.dump([python_group, java_group], file)


def read_management_system() -> list[Group]:
    with open("management_system.pkl", "rb") as file:
        return pickle.load(file)
