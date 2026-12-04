from ..models import Teacher


class TeacherService:

    @staticmethod
    def get_all():
        return Teacher.objects.all()

    @staticmethod
    def get_by_id(teacher_id):
        return Teacher.objects.get(id=teacher_id)

    @staticmethod
    def create(data):
        return Teacher.objects.create(**data)

    @staticmethod
    def update(teacher_id, data):
        teacher = Teacher.objects.get(id=teacher_id)

        for key, value in data.items():
            setattr(teacher, key, value)

        teacher.save()
        return teacher

    @staticmethod
    def delete(teacher_id):
        Teacher.objects.get(id=teacher_id).delete()

    @staticmethod
    def get_courses(teacher_id):
        return Teacher.objects.get(id=teacher_id).courses.all()
