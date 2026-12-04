from ..models import Student


class StudentService:

    @staticmethod
    def get_all():
        return Student.objects.all()

    @staticmethod
    def get_by_id(student_id):
        return Student.objects.get(id=student_id)

    @staticmethod
    def create(data):
        return Student.objects.create(**data)

    @staticmethod
    def update(student_id, data):
        student = Student.objects.get(id=student_id)

        for key, value in data.items():
            setattr(student, key, value)

        student.save()
        return student

    @staticmethod
    def delete(student_id):
        Student.objects.get(id=student_id).delete()

    @staticmethod
    def get_courses(student_id):
        return Student.objects.get(id=student_id).enrollments.all()
