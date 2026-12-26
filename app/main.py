from dataclasses import dataclass


@dataclass
class Teacher:
    name: str


@dataclass
class Subject:
    name: str
    teacher: Teacher


@dataclass
class Student:
    name: str
    age: int
    subjects: list[Subject]


@dataclass
class School:
    students: list[Student]
    subjects: list[Subject]

    def get_students(self, subject: Subject) -> list[Student]:
        return [
            student
            for student in self.students
            if subject in student.subjects
        ]

    def get_subjects(
        self, teacher: Teacher
    ) -> list[Subject]:
        return [
            subject
            for subject in self.subjects
            if subject.teacher == teacher
        ]
