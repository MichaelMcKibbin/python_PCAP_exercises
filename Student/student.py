class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def __eq__(self, other):
        return (
            isinstance(other, Student)
            and self.student_id == other.student_id
            and self.name == other.name
            and self.grade == other.grade
        )