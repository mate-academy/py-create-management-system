import dataclasses
import pickle


from datetime import datetime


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
    students: list[Student]


def write_groups_information(input_group: list[Group]) -> int:

    number_of_students = 0

    with open("groups.pickle", "wb") as output_file:
        for group in input_group:
            pickle.dump(group, output_file)
            if len(group.students) > number_of_students:
                number_of_students = len(group.students)

    return number_of_students


def write_students_information(input_student: list[Student]) -> int:

    with open("students.pickle", "wb") as output_file:
        for student in input_student:
            pickle.dump(student, output_file)

    return len(input_student)


def read_groups_information() -> str:

    dict_of_specialty = {}

    with open("groups.pickle", "rb") as input_file:
        while True:
            try:
                group = pickle.load(input_file)
                dict_of_specialty[group.specialty.name] = True
            except EOFError:
                break

    list_of_specialties = []

    for key in dict_of_specialty:
        list_of_specialties.append(key)

    return list_of_specialties


def read_students_information() -> list[Student]:

    students = []

    with open("students.pickle", "rb") as input_file:
        while True:
            try:
                student = pickle.load(input_file)
                students.append(student)
            except EOFError:
                break

    return students
