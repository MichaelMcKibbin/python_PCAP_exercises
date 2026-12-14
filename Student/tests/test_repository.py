from student import Student
from repository import StudentRepository


def test_add_student():
    repo = StudentRepository()
    student = Student(1, "Alice", 85)

    repo.add_student(student)

    assert repo.students == [student]


def test_find_existing_student():
    repo = StudentRepository()
    student = Student(1, "Alice", 85)
    repo.add_student(student)

    result = repo.find_by_id(1)

    assert result == student


def test_find_missing_student_returns_none():
    repo = StudentRepository()

    result = repo.find_by_id(99)

    assert result is None


def test_duplicate_student_id_is_not_added():
    repo = StudentRepository()

    repo.add_student(Student(1, "Alice", 85))
    repo.add_student(Student(1, "Bob", 70))

    assert len(repo.students) == 1
    assert repo.students[0].name == "Alice"