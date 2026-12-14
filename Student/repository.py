class StudentRepository:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        if not any(s.student_id == student.student_id for s in self.students):
            self.students.append(student)

    def find_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None